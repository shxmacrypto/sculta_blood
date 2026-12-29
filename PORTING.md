# Porting Sculta to Blood

Goal: replace every Rust crate with Blood, with the same scripts, commands and results, but faster and smaller. Limits for the main program (`sculta.exe` = CLI + MCP + HTTP server): **1.2 MB**, start under 8 ms, half of the Rust time on `bench/csg`. Extra tools (print, cad, sheet, fem) are separate programs.

The Rust in `crates/` is the reference. It stays until parity is proven. Never edit it. Compiled reference programs: `C:/Users/you/AppData/Local/sculta-ref/*.exe`.

## Setup
`source env.sh` in Git Bash, then `export BLOOD_JOBS=4` (many agents share this PC). Read the `blood` skill first: `C:/Users/you/.claude/skills/blood/SKILL.md` and its `references/`. `blood guide TOPIC` and `blood map --sig 'std.x.*'` answer the rest. Blood is pre-alpha: never write it from memory.

Loop: edit, `blood check`, `blood test -k NAME`. Before you finish: `blood check`, all your tests, `blood lint` (ignore `unwired_export`: other modules are being written at the same time).

## Names: how to call code that does not exist yet
Everybody works at the same time, so names follow the Rust exactly:

| Rust | Blood |
|---|---|
| `sculta_core::ops::foo(a, b)` | `sculta.ops.foo(a, b)`, same argument order, in `src/core/ops/*.blood` |
| `sculta_core::x::T`, `T::f` | `sculta.x.T`, `sculta.x.T.f` |
| crate `sculta-lang`, `-cli`, `-mcp`, `-server`, `-print`, `-cad`, `-sheet`, `-fem`, `-wasm` | `sculta.lang`, `sculta.cli`, ... in `src/lang`, `src/cli`, ... |
| `Result<T, String>` | `-> T fails { sculta.Error }`, `fail sculta.Error { msg: "..." }`, same message text |
| `&PolyMesh`, `&mut PolyMesh`, `PolyMesh` by value | `m: PolyMesh`, `mut m: PolyMesh`, `move m: PolyMesh` |
| `usize`/`u64` counts and indexes in signatures | `u64`; vertex indexes stored in arrays are `u32` |
| `&[T]`, `&str`, `&[(f64, f64)]` | `[T]`, `str`, `[(f64, f64)]` |
| `Option<T>`, `f64`, tuples | the same |
| `HashMap` in results | `Map`, or a sorted `Vec` where Rust used `BTreeMap` |

- You own your namespaces and only edit files in them. If a foundation type must change, add a defaulted field and say so in your report.
- Need a function of another namespace that is not there yet? Put a stub with the signature from the table in `src/stubs_local.blood` (ignored by Git). Never commit stubs. List them in your report.
- `PolyMesh` methods belong to `sculta.mesh`. Put your own mesh helpers in your namespace as free functions.

## The mesh is different on purpose
`src/core/mesh_types.blood`: faces are 40-byte values pointing into one `corners` array, tags are interned sets, UVs and colours are optional arrays parallel to `corners`. So a mesh is a few flat arrays, with no allocation per face. Keep it that way: build with `m.corners`/`m.faces` directly in hot code, and copy tags by id (remap a mesh's `tagsets` once when merging, never per face).

## Port behaviour, not lines
- Same observable result: same geometry, tags, messages, report text and options. Vertex order may differ; volume, area, bounds, topology and warnings may not.
- The Rust carries many special fast paths, `unsafe` tricks, caches and SmallVec work. Leave them out unless a measurement in Blood says otherwise. One good algorithm on flat arrays beats five special cases, in speed and in size.
- Small binary: few generic instantiations, tables instead of repeated code, one helper instead of near copies, no big embedded data without need. Share one writer (`std.bytes.Bytes`) for output.
- Fast: preallocate, reuse buffers, sort packed `u64` keys instead of hashing where possible, take `let vs: [sculta.math.Vec3] = m.verts` once before a loop, `@inline` tiny helpers, `@cold` error paths. Parallelism (`std.tasks`) only where it clearly pays.
- No external package without a reason: check `blood pkg` and `std` before writing a codec, and weigh the size.
- Results must be the same on every run: never let `Map` order or time leak into output.

## Tests
Port the Rust tests that check behaviour of your module (inline `#[cfg(test)]` and `crates/*/tests`) to `*_tests.blood` next to the code, plus edge cases: empty input, zero sizes, NaN, huge and tiny scales, touching and coplanar faces. Never weaken an expected value to make a test pass. A test that cannot pass yet goes in your report with the reason.

## Rules for every agent
- Work only in your own checkout. Commit often (small commits, WIP is fine): the quota can stop you at any moment, and only commits survive. Never push. End commit messages with the line `Co-Authored-By: Claude <noreply@anthropic.com>`.
- Never open a window. Do not touch the mouse or keyboard. Kill what you start.
- Commands should end within a minute or two. Split long test runs and run parts side by side.
- Do not start other agents.
- Final report, under 40 lines: what works, tests passed/failed with counts, what is missing compared with the Rust, stubs others must provide, speed measured, commit hash.
