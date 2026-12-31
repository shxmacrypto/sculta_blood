# Size and start time of `sculta.exe`

Measured on 2026-12-30 with Blood 0.0.26, Clang 23.1.7, Windows x86-64. The program is `sculta.cli.main`: command line, MCP server and HTTP server in one file.

| Build | Before (`b19be59`) | Now |
|---|---|---|
| **`scripts/build_small.py`, what the installers and releases ship** | | **3,996,672** |
| `blood build --release --opt z --lto full` | 4,179,968 | |
| `blood build --release` | 6,439,424 | 6,209,536 |
| Rust `sculta.exe` | 7,404,544 | |

"Now" includes 91 KB of fixes that `blood` gained during this work: the shipped build of the `b19be59` sources is 3,905,536 bytes, and the detailed weights below are of that one.

The other tools, shipped build of the same sources: `sculta-print` 3,807,744, `sculta-cad` 3,884,544, `sculta-sheet` 1,373,184, `sculta-fem` 983,040.

The shipped build is 36 % smaller than a plain release build and as fast.

**The 1.2 MB goal is out of reach.** The smallest build that keeps every feature and check is 3,702,272 bytes (same sources), and it costs 11 to 18 % more CPU cycles on booleans, up to 36 % on one script. Deleting every safety check (which nobody should ship) removes only about 0.40 MB more. What remains is almost entirely code that exists once. See "What further steps would cost".

## Build it

<!-- doc-test: skip (builds the program from the repository) -->
```bash
export BLOOD_JOBS=3
python scripts/build_small.py                        # sculta.cli.main -> out/sculta.exe
python scripts/build_small.py sculta.print.main out/sculta-print.exe
```

`scripts/install.sh`, `scripts/install.ps1`, the release workflow and the Dockerfile use it. The install scripts make a plain release build instead when Python 3.8 is missing, when the small build fails, or with `SCULTA_BUILD=fast`. Tested on Windows only: the Linux and macOS paths have not been run.

It is `blood build --release --opt z --lto full`, with `scripts/small_cc.py` standing in for clang (`BLOOD_CC`). The stand-in makes four changes:

1. **The inner loops are compiled for speed** (the `FAST` list): booleans, smooth blends, voxel remeshing, the UV solver, the rasterizer, STEP faces, number printing, deflate. This costs 0.20 MB and brings back the speed of a plain release build. A function renamed later drops out of the list silently, so measure `bench/csg` after a large rename.
2. **Trap records keep the function and line number, but lose the file text.** Blood stores a `"src/core/mesh.blood:42"` text for almost every check. Before: `bounds_check in sculta:sculta.mesh.f at src/core/mesh.blood:42`. After: `bounds_check in sculta.mesh.f (line 42)`.
3. **`WS2_32.dll` and `bcrypt.dll` load at their first use** (Windows). This is not in `package.blood`, where it turns off the result cache of `blood test`.
4. The package name is dropped from function names in those records.

Checked: bounds traps and stack overflows still print their message and backtrace and exit with 101.

It depends on the text form of Blood's IR. If a Blood update changes it, nothing matches, and the program is merely larger. Compare the size after an update.

## What weighs

The shipped program: `.text` 3.41 MB, `.rdata` 0.43 MB.

| | Weight | Bytes |
|---|---|---|
| 1 | `std` functions (maps, sorts, deflate, files, processes, float printing) | 637,909 |
| 2 | `sculta.lang` | 560,383 |
| 3 | `sculta.boolean` | 291,942 |
| 4 | `sculta.formats` | 226,090 |
| 5 | `sculta.cli` | 168,363 |
| 6 | `sculta.scene` | 143,167 |
| 7 | `sculta.ops` | 139,885 |
| 8 | Trap records: 73,136 for sites, 64,848 for function names (459,291 before) | 137,984 |
| 9 | Text constants (messages, spec, help) | 126,652 |
| 10 | `sculta.uv` | 112,681 |

Next: `render` 107,723; constant tables 96,922 (mostly deflate and float printing in `std`); `export` 92,012; `step_brep` 86,895; `import` 84,795; `primitives` 79,196; `mcp` 65,220.

Largest single functions, with what LLVM inlined into them because it is called once: `lang.Run.builtin` 77,044, `lang.Run.shape_call` 66,127, `export.write_glb_plan` 48,669, `uv.unwrap_prepared` 44,773, `lang.Run.finish` 36,576, `bevel_edge_pairs_profiled` 34,738, `render.draw_views` 34,245, `boolean.run_pass` 30,577, `cli.convert` 30,447.

By kind of instruction (engine and language, before): moves between registers and memory 19 %, address calculations 12 %, jumps 11 %, stack loads and stores 18 %, calls 7 %. Trap calls and their arguments are 77 KB, under 3 %.

## What was reduced

- **One sort, `sculta.sort.by`.** `Vec.sort_by` is compiled again for each element type and comparison, about 5 KB each, 29 times. The shared one sorts indexes through a single non-generic function.
- **Out-of-line output, `sculta.out.text/byte/u16_le/u32_le`.** `std.bytes.Bytes.push_str` is `@inline(always)`: 30 to 60 bytes at each of several hundred calls. Per-vertex loops keep the inline pushes.

Together about 145 KB of the main program. The trap records give another 319 KB. Both were measured before the last merge.

`src/lang`, `src/cli` and `src/server` were converted too. The language is already driven by tables, so its remaining weight is not duplication.

## Speed against a plain release build

CPU cycles of the whole process, in millions, both programs from the same source. The runs alternate. The ratio compares medians, and the one in brackets compares the smallest runs. Wall time is useless on a busy PC, and the ratios move by about 0.05 between series.

`bench/csg`, 90 rounds:

| Script | Release | Shipped | Ratio |
|---|---|---|---|
| bracket_agent | 74.6 | 71.0 | 0.95 (0.97) |
| chain40_holes | 108.5 | 108.8 | 1.00 (0.96) |
| flange72_batch | 97.0 | 94.4 | 0.97 (1.03) |
| mill_slots_bores | 54.2 | 51.4 | 0.95 (0.95) |
| plate100_batch | 82.1 | 82.1 | 1.00 (0.98) |
| plate20_batch | 37.0 | 32.9 | 0.89 (0.91) |
| seq24_bosses_union | 69.3 | 68.9 | 0.99 (0.99) |
| seq30_holes | 107.5 | 110.1 | 1.02 (1.06) |
| **Geometric mean** | | | **0.97 (0.98)** |

Without the `FAST` list the mean was 1.11 to 1.18, with `flange72_batch` at 1.23 to 1.36.

Other work, 14 rounds. The exports write a mesh of 31,744 faces:

| | Ratio |
|---|---|
| Voxel remesh | 0.95 (1.01) |
| Smooth blend | 1.04 (0.97) |
| Subdivision | 0.99 (1.00) |
| Bevel | 0.84 (0.86) |
| Export GLB / STL / OBJ / 3MF / STEP | 0.96 / 1.02 / 1.09 / 1.03 / 1.06 (1.02 / 1.00 / 1.08 / 1.02 / 1.05) |
| PNG preview | 1.04 (1.01) |
| Critique | 0.95 (0.98) |
| `unwrap` of 6,912 faces | 0.96 (0.97) |

## Start time

An empty script, 89 rounds, in millions of cycles:

| | Smallest | Median |
|---|---|---|
| Before, `--opt z --lto full` | 38.6 | 44.5 |
| Plain release, new source | 38.7 | 45.3 |
| Shipped | 31.7 | 36.3 |
| Rust | 24.3 | 30.2 |

The gain comes from the two DLLs loaded on demand. In an earlier series an empty Blood program cost 23.4, and a run that only reports a missing file 24.7, so little start cost is left outside the Blood runtime.

## Tried and rejected

- **LLVM's outliner with unwind tables removed**: 155 KB smaller for the outliner and 60 KB for the tables, but booleans took 8 to 17 % more cycles, and a stack overflow ended the program silently (exit 127) instead of reporting it. The outliner alone fails: LLVM 23 rejects the result (`starting epilogue (.seh_startepilogue) before prologue has ended`).
- No frame pointer: 29 KB larger. `/OPT:ICF`, function merging, `lldlto=1` and `3`: nothing or larger.
- Removing inline hints: no change, Blood already leaves them out with `--opt z`.
- Keeping maths and map functions out of line: larger.
- Executable packers: not used, antivirus programs flag them.

## What further steps would cost

| Step | Gain | Cost |
|---|---|---|
| Leave out the `FAST` list | 0.20 MB | 11 to 18 % on booleans, 47 % on smooth blends, 30 % on PNG previews |
| Outliner and no unwind tables | about 0.2 MB | a further 8 to 17 % on booleans, silent stack overflows |
| No safety checks | about 0.4 MB | wrong results or memory errors instead of a clean stop |
| Move rare formats (FBX, DAE, USD, AMF, X3D, VOX, DXF...) to a second program | at most 0.23 MB | a second file to ship and find |
| Move the MCP and HTTP servers to a second program | about 0.1 MB | the single `sculta.exe` |

All of them together stay above 2.6 MB.

## For the owners of other modules

- `src/core/boolean`: `sculta.sort.by` for the `sort_by` calls in `assemble.blood` (`wedge_order`, 5.6 KB) and `contacts.blood`. Measure `bench/csg` before and after: the shared sort was about 5 % slower than `std` on 5,000 random items. `certified_as_is` (25.5 KB) and `Arr.close_up` (24.5 KB) are the functions to look at first.
- `src/core/boolean` and every other module in the `FAST` list: after renaming a hot function outside `boolean`, `bvh4`, `cdt`, `box_grid`, `sdf_blend` and `math`, update `scripts/small_cc.py`.
- `src/lang`: strings created and dropped at each step cost 20 KB of drop code in the engine and language program. Prefer `[u8]` or `str` views of the source to owned `str` values.
- Everywhere: call `sculta.sort.by` instead of `sort_by`, or `.sort()` on tuples and structs. Keep `.sort()` for `u32` and `u64`: it is a radix sort, already present once.

## Measure again

<!-- doc-test: skip (builds the program from the repository) -->
```bash
SCULTA_MAP=out/sculta.map python scripts/build_small.py       # Windows
python scripts/blood_size.py out/sculta.map --top 40           # also: --grep sculta.lang
```
