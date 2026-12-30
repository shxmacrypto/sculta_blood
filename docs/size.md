# Size and start time of `sculta.exe`

Measured on 2026-12-30 with Blood 0.0.26, Clang 23.1.7, Windows x86-64. Every size uses `--release --opt z --lto full`.

| Program | Before | Same command, new source | `scripts/build_small.sh` |
|---|---|---|---|
| `sculta.cli.main` (CLI, MCP, HTTP server) | 4,163,584 | 4,018,688 | **3,699,712** |
| `sculta.dev.evaluate.main` (engine and language only) | 3,551,744 | 3,414,016 | 3,139,584 |

For comparison: 6.42 MB with a plain `--release` build, 7.40 MB for the Rust `sculta.exe`.

**The 1.2 MB goal is out of reach.** Deleting every safety check of the engine and language program (which nobody should ship) removes only 0.40 MB. What remains is almost entirely code that exists once. See "What further steps would cost".

## Build it

```bash
export BLOOD_JOBS=3
scripts/build_small.sh                          # sculta.cli.main -> out/sculta.exe
scripts/build_small.sh sculta.print.main out/print.exe
```

It is the normal `blood build`, with `scripts/small_cc.py` standing in for clang (`BLOOD_CC`). Python 3 is needed for this build only. The stand-in makes three changes:

1. **Trap records keep the function and line number, but lose the file text.** Blood stores a `"src/core/mesh.blood:42"` text for almost every check. Before: `bounds_check in sculta:sculta.mesh.f at src/core/mesh.blood:42`. After: `bounds_check in sculta.mesh.f (line 42)`.
2. **`WS2_32.dll` and `bcrypt.dll` load at their first use.**
3. The package name is dropped from function names in those records.

Checked: bounds traps and stack overflows still print their message and backtrace and exit with 101.

It depends on the text form of Blood's IR. If a Blood update changes it, nothing matches, and the program is merely larger. Compare the size after an update.

## What weighs

`sculta.cli.main`, new source, normal build: `.text` 3.20 MB, `.rdata` 0.75 MB.

| | Weight | Bytes |
|---|---|---|
| 1 | `std` functions (maps, sorts, deflate, files, processes, float printing) | 619,099 |
| 2 | `sculta.lang` | 570,133 |
| 3 | Trap records: 273,792 file texts, 109,440 sites, 76,059 function names | 459,291 |
| 4 | `sculta.formats` | 225,733 |
| 5 | `sculta.cli` | 168,480 |
| 6 | `sculta.boolean` | 148,174 |
| 7 | `sculta.scene` | 142,849 |
| 8 | `sculta.ops` | 139,502 |
| 9 | Text constants (messages, spec, help) | 126,662 |
| 10 | `sculta.render` | 110,291 |

Next: `uv` 100,501; constant tables 96,942 (mostly deflate and float printing in `std`); `export` 91,525; `import` 85,019; `primitives` 78,674; `step_brep` 76,506; `mcp` 65,060.

Largest single functions, with what LLVM inlined into them because it is called once: `lang.Run.builtin` 76,894, `lang.Run.shape_call` 65,361, `export.write_glb_plan` 47,990, `uv.unwrap_prepared` 43,231, `step_brep.lift_or_fail` 41,704, `lang.Run.finish` 36,591, `bevel_edge_pairs_profiled` 34,754, `cli.convert` 30,741, `boolean.run_pass` 28,808, `cli.ledger_command` 28,026.

By kind of instruction (engine and language, before): moves between registers and memory 19 %, address calculations 12 %, jumps 11 %, stack loads and stores 18 %, calls 7 %. Trap calls and their arguments are 77 KB, under 3 %.

## What was reduced

- **One sort, `sculta.sort.by`.** `Vec.sort_by` is compiled again for each element type and comparison, about 5 KB each, 29 times. The shared one sorts indexes through a single non-generic function.
- **Out-of-line output, `sculta.out.text/byte/u16_le/u32_le`.** `std.bytes.Bytes.push_str` is `@inline(always)`: 30 to 60 bytes at each of several hundred calls. Per-vertex loops keep the inline pushes.

Together: 145 KB of the main program. The trap records give another 319 KB.

## Start time

CPU cycles of the whole process for an empty script, smallest of many runs. Wall time is useless on a busy PC.

START_TABLE

A missing-file run, which does no work, cost 31.3 million cycles against 23.4 for an empty Blood program. The two system DLLs were most of that gap: with both loaded on demand it fell to 24.7.

## Tried and rejected

- **LLVM's outliner with unwind tables removed**: 155 KB smaller for the outliner and 60 KB for the tables, but booleans took 8 to 17 % more cycles, and a stack overflow ended the program silently (exit 127) instead of reporting it. The outliner alone fails: LLVM 23 rejects the result (`starting epilogue (.seh_startepilogue) before prologue has ended`).
- No frame pointer: 29 KB larger. `/OPT:ICF`, function merging, `lldlto=1` and `3`: nothing or larger.
- Removing inline hints: no change, Blood already leaves them out with `--opt z`.
- Keeping maths and map functions out of line: larger.
- Executable packers: not used, antivirus programs flag them.

## What further steps would cost

| Step | Gain | Cost |
|---|---|---|
| Outliner and no unwind tables | about 0.2 MB | 8 to 17 % on booleans, silent stack overflows |
| No safety checks | about 0.4 MB | wrong results or memory errors instead of a clean stop |
| Move rare formats (FBX, DAE, USD, AMF, X3D, VOX, DXF...) to a second program | at most 0.23 MB | a second file to ship and find |
| Move the MCP and HTTP servers to a second program | about 0.1 MB | the single `sculta.exe` |

All of them together stay above 2.7 MB.

## For the owners of other modules

- `src/lang`: replace `X.sort_by { a, b => ... }` with `sculta.sort.by(mut X, { a, b => ... })` in `calls.blood`, `parse.blood` and `run.blood` (4 calls; the one in `warn_named_only` alone weighs 6.6 KB).
- `src/core/boolean`: the same for the 3 calls in `assemble.blood` (`wedge_order`, 5.6 KB) and `contacts.blood`. Measure `bench/csg` before and after: the shared sort was about 5 % slower than `std` on 5,000 random items.
- `src/lang`: strings created and dropped at each step cost 20 KB of drop code in the engine and language program. Prefer `[u8]` or `str` views of the source to owned `str` values.
- `src/cli` (18 `push_byte`), `src/server` (5 `push_str`): use `sculta.out.*`.
- Everywhere: call `sculta.sort.by` instead of `sort_by`, or `.sort()` on tuples and structs. Keep `.sort()` for `u32` and `u64`: it is a radix sort, already present once.
- Release scripts: call `scripts/build_small.sh`.

## Measure again

`scripts/blood_size.py FILE.map [--top N] [--grep TEXT]` ranks a program by namespace and function. The map comes from the final link: run the `lld-link` command that `blood build` starts, with `/lldmap:FILE` added. Its inputs are bitcode files with the real function names; the PDB of `--symbols` has none.
