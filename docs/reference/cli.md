# Command line reference

`sculta` (version 0.7.0) holds the command line and both servers.

## Subcommands

| Subcommand | Description |
| --- | --- |
| `eval` | Evaluate a script from a file or stdin, print the observation, and optionally export a mesh, PNG or SVG. |
| `lint` | Evaluate a script and run the craftsmanship checks and the pairwise contact graph. |
| `render` | Evaluate a script and write a PNG preview. |
| `draw` | Evaluate a script and write a 3-view SVG drawing. |
| `inspect` | Report invariants and features of a mesh or 2D profile file (`.glb`, `.gltf`, `.obj`, `.stl`, `.3mf`, `.ply`, `.off`, `.usda`, `.usdz`, `.dae`, `.amf`, `.x3d`, `.wrl`, `.fbx`, `.vox`, `.dxf`, `.svg`). |
| `convert` | Convert 3D and 2D files and scripts, with units, axes, extrude, section, voxels and multi-part scenes. |
| `spec` | Print the language reference, a `--topic`, or the `--gbnf` grammar. |
| `ledger` | Count the tokens of a session journal. |
| `doctor` | Offline environment check. |
| `mcp` | Start the MCP server on stdio. |
| `serve` | Start the HTTP server. |
| `version`, `--version`, `-V` | Print the version. |
| `help`, `--help`, `-h` | Print usage. |

For the options of one subcommand, run `sculta help <subcommand>`, `sculta <subcommand> --help` or `sculta <subcommand> -h`.
Use `--` before filenames that start with a dash. For example, `sculta eval -- --help` reads a file named `--help`.
To read the language reference in the terminal, run `sculta spec`.

## `eval` options

| Flag | Default | Behavior |
| --- | --- | --- |
| `--dialect`, `-d <pipe\|compact>` | `pipe` | Select `Sculta-Pipe` (`pipe`) or `Sculta-DSL` (`compact`). |
| `--unit`, `-u <m\|cm\|mm\|um\|in\|ft>` | `m` | Set initial scene model unit before evaluating script. |
| `--strict` | Enabled | Enforce watertightness, zero non-manifold edges, finite vertices, and non-degenerate volume. |
| `--no-strict` | Disabled | Disable strict invariant rejection and exit code `3`. |
| `--critique` | Disabled | Append deterministic craftsmanship lint & assembly contact diagnostics. |
| `--profile <general\|mechanical\|print>` | `general` | Select lint threshold profile (`general`, `mechanical`, or `print`) for `lint` and `eval --critique`. |
| `--json` | Disabled | Print full `Observation` JSON to stdout instead of compact text. |
| `--pivot <origin\|center\|base>` | `origin` | Default glTF node origin for every part (`.glb`/`.blend`): geometry is written relative to the pivot and the node is translated to it, so world placement is unchanged. `base` is the bottom centre engines expect. A script `pivot(...)` statement or `part \| pivot(...)` overrides it. Part pivots disable mesh deduplication. [Group origins](language-and-formats.md#group-origins-in-scene-glbs) are independent. |
| `--smooth <deg>` | `35` | Auto-smooth angle for parts that never call `smooth()` / `flat()` (`0` = flat). A script `smooth(...)` / `flat()` statement overrides it. |
| `--scene` | Disabled | Export/render/draw ALL named parts together (`.glb`/`.blend` nodes, multi-object `.obj`/`.3mf`, multi-solid `.step`, combined `.stl`, and full-scene `.png`/`.svg`). Without `--scene`, only the last-modified part exports (a stderr `NOTE:` warns when `parts > 1`). |
| `--out`, `-o <path>` | None | Export mesh (`.glb`, `.obj`, `.stl`, `.3mf`, `.step`, `.blend` via Blender bridge). |
| `--render <path.png>` | None | Render PNG preview alongside `eval`. |
| `--view <view>` | `quad` | Camera view for `--render` / `render`: `quad`, `front`, `back`, `right`, `left`, `top`, `iso`. |
| `--size <px>` | `512` | Output PNG dimension in pixels (`quad` renders 4-view preview at `size`). |
| `--draw <path.svg>` | None | Emit 3-view orthographic SVG engineering drawing. |
| `[file\|-]` | stdin | Script file path; reads stdin when omitted or `-`. |


## `render`, `draw`, and `spec` options

### `render`

The default `quad` shows front, right, top and isometric views. When a projected bounding box is more than 8 times as wide as it is tall or vice versa, that panel switches to an alternate isometric view (`ISO-B`, `ISO-L`, then `ISO-F` in panel order). To inspect a thin edge directly, request a single view such as `--view front`.

- `sculta render [options] --out preview.png [file|-]`
- Explicit camera: `sculta render --camera frame.json --out preview.png scene.sculta`.
  One file describes one frame, e.g.
  `{"eye":[3,-4,2],"target":[0,0,0],"up":[0,0,1],"width":800,"height":600,"ortho_height":4}`.
  Vectors use Sculta scene units and axes (Z up). Supply exactly one vertical projection
  parameter: `ortho_height` in scene units or `fov_y_degrees` between 0 and 180.
  Each image dimension accepts 1 through 2048 pixels. The near plane is 0.0001 times
  the eye-to-target distance. These frames can be stored in a list for a camera path.

### `draw`

- `sculta draw [options] --out blueprint.svg [file|-]`

### `convert`

Convert 3D/2D assets and `.sculta` scripts across 20 formats:
- **Import (`sculta convert`):** `.glb`, `.gltf`, `.obj`, `.stl`, `.3mf`, `.ply`, `.off`, `.usda`, `.usdz`, `.dae`, `.amf`, `.x3d`, `.wrl`, `.fbx`, `.vox`, `.dxf` (2D extrude), `.svg` (2D extrude), `.sculta` (script), and `.blend` (via local Blender bridge). For `.step`/`.stp` inputs, use `sculta-cad convert`.
- **Export:** `.glb`, `.gltf`, `.obj`, `.stl` (binary or `--ascii`), `.3mf`, `.ply` (binary LE or `--ascii`), `.off`, `.usda`, `.usdz`, `.dae`, `.amf`, `.x3d`, `.wrl`, `.vox`, `.dxf` (3D `3DFACE` or 2D `--section`), `.step`/`.stp`, `.svg` (3-view blueprint or 2D `--section`), `.png`, and `.blend`/`.fbx` (via local Blender bridge).

- Positional: `sculta convert [OPTIONS] <input> <output>`
- Multi-output single pass: `sculta convert [OPTIONS] <input> -o a.glb,b.usdz,c.step,preview.png`
- STEP CAD input: `sculta-cad convert [OPTIONS] <input.step> <output> | -o a.glb,b.3mf,cut.dxf`
- Options:
  - `--from <fmt>` / `--to <fmt>`: explicit format override (inferred from file extensions by default; accepts `sculta` for scripts).
  - `--dialect <pipe|compact>`: script dialect when converting `.sculta` inputs (default `pipe`).
  - `--from-unit <m|cm|mm|um|in|ft>` and `--to-unit` / `--unit` / `-u <m|cm|mm|um|in|ft>`: unit scaling and metadata tagging (defaults to file unit for `.glb`/`.gltf`, `.3mf`, `.usda`/`.usdz`, `.dae`, `.amf`, `.fbx`, and `.step`).
  - `--from-up <auto|y|z>` and `--to-up <auto|y|z>`: coordinate up-axis conversion (`auto` follows Y-up for glTF/GLB/USD/X3D/VRML/FBX/Blend and Z-up for CAD/mesh formats).
  - `--merge`: merge multi-part inputs into a single mesh (default preserves named parts and groups).
  - `--repair`: run topology-preserving mesh healing (`repair_mesh` — vertex welding, degenerate/duplicate cleanup, boundary T-junction splitting, non-manifold pruning, winding propagation & hole capping) on imported meshes before exporting.
  - `--ascii` / `--binary`: select ASCII or binary encoding for `.stl` and `.ply` outputs (default binary).
  - `--extrude <depth>`: extrusion height along Z when importing 2D `.dxf` or `.svg` profiles (default `1.0`, automatic hole nesting).
  - `--section <z>`: slice 3D mesh at elevation `z` and write 2D cross-section cut paths to `.dxf` (`LWPOLYLINE`) or `.svg`.
  - `--voxel-res <4..=128>`: longest-axis voxel resolution when exporting `.vox` (default `32`).
  - `--pivot <origin|center|base>` and `--smooth <deg>`: glTF/GLB/Blend/FBX node pivot and auto-smooth angle (`0` = flat).
  - `--size <px>` and `--view <quad|front|back|right|left|top|iso>`: preview options when writing `.png`.
  - `--json`: emit a machine-readable JSON conversion report to stdout.

### `spec`

- `spec [--dialect pipe|compact] [--topic <deform|curves|uv|normals|remesh|scene|stdlib|limits>] [--gbnf]` (also accepts topic as a positional argument, e.g. `sculta spec stdlib`).
- Preview render mode flag on `eval`/`render`/`lint`/`draw`: `--mode shaded|section|wire|scale` (`section` = mid-plane cutaway with hatched cap; `wire` = clay + full mesh edge overlay; `scale` = orthographic ruler ticks + scale bar); pass `--aa` for opt-in 2x supersampled antialiasing on PNG previews.

### `doctor`

- `sculta doctor [--json]`: offline environment self-check reporting version and platform, `wasm/sculta.wasm` status, optional `node`/`npm` versions, and `SCULTA_MCP_ROOT` validation (the rules of `sculta mcp`). Missing optional tools are informational; an invalid `SCULTA_MCP_ROOT` reports an error and exits `1`.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Evaluation and all requested exports/renders succeeded. |
| `1` | Script syntax/evaluation error, export error, or file I/O error. |
| `2` | Invalid CLI argument, missing required flag value, or unknown subcommand. |
| `3` | Strict manifold/invariant check failed (`--strict` auto-rollback or `obs.ok == false`, e.g. `WT!=ok`, `NM>0`, self-intersection). |

## Approximate booleans

When a Boolean result depends on shifting the tool, strict evaluation rolls back
with `SCULTA_BOOLEAN_APPROXIMATE`. The CLI defaults to strict mode, exits with
code 3 and writes no output for that operation.

Use `--no-strict` or a session with `strict: false` to inspect the result. The
warning reports the largest measured movement of a tool vertex in model units.
Output error can be larger. Check `boolean_approximate` in eval or lint JSON,
or `asset.extras.boolean_approximate` in a GLB. The flag covers the entire
scene, including exports of unaffected parts. To resume strict evaluation and
export, undo the shifted operation, restore a clean checkpoint or reset the scene.

HTTP binary responses and the JavaScript one-shot helpers `exportMesh`,
`renderPng` and `drawSvg` reject known approximations even in permissive mode.
Request HTTP `format=json` to read the warning. In JavaScript, review the
observation from `session.eval(code, { strict: false })` before calling
`session.exportBytes(...)` or `session.exportSceneBytes(...)`.

## Lint codes

`sculta lint`, `eval --critique`, and MCP `inspect({ lint: true })` report these codes.
Thresholds appear in the order `general` (default), `mechanical` and `print`. Select a profile with `--profile`.

Even a clean `sculta lint --profile print` report can miss an unsupported shelf.
Use `sculta-print check part.sculta` to check overhangs, bridges, cantilevers and bed adhesion.

| Code | Severity | Reported when |
| --- | --- | --- |
| `INVALID_SOLID` | warn | The part is open or non-manifold, has inconsistent winding or non-finite vertices, or has negligible volume. Lint skips the other per-part checks. |
| `FLOATING_SHELL` | warn | A part has a shell that is separate from its main body. Copies placed on purpose, by instancing or by patterns with `union=false`, are not reported. |
| `DEGENERATE_FACES` | warn | More than 0.5% of the part's faces are slivers (all profiles). |
| `THIN_WALL` | warn | The wall thickness estimate `2 * volume / area` is under 0.5% / 0.5% / 1% of the bounding box diagonal. |
| `EXTREME_ASPECT` | warn | The longest bounding box side divided by the shortest exceeds 45 / 25 / 20. For sheets (middle side at least 3 times the shortest), the limits are 200 / 100 / 80. |
| `RAW_BOX` | info | With `--raw-box`, the only object has 8 vertices and 6 faces. |
| `OVERLAPPING_SHELLS` | warn | Shells of one valid part, or of an instance prototype, pass through each other. |
| `SELF_INTERSECTION` | warn | Faces of one shell pass through each other. |
| `PART_INTERSECTION` | warn | Two parts interpenetrate (contact kind `INTERSECTING`). |
| `GRAZING_GAP` | warn | Two parts do not touch but are closer than 0.03% / 0.05% / 0.05% of the diagonal of their joint bbox, or than `--contact-tolerance LEN` when given (contact kind `NEAR_GAP`). |
| `CONTACT_CHECK_INCOMPLETE` | warn | The scene has more candidate part pairs than the contact check examines (4,096), so some contacts may be missing from the report. Lint fewer parts at a time. Reported on `scene`. |
| `SCULTA_BOOLEAN_APPROXIMATE` | warn | A Boolean operation in the scene history used a shifted tool. The shift distance does not bound the error in the result. Reported on `scene`. |
| `SUBSURF_SEAM_WRINKLE` | warn | Uncreased `subsurf()` created a ring of new sharp convex ridges (`>15°`) along a concave seam (e.g. after `add()`). Pass `crease=true` or `crease=20` to keep boolean seams clean. Reported on `scene`. |
| `EMPTY_SCENE` | warn | The scene has no part or instance to check. `eval --critique` omits this warning because the observation already says `parts=0`. |

## Environment variables

| Variable | Used by | Effect |
| --- | --- | --- |
| `BLENDER_BIN` | `sculta` | Blender used for `.blend` and `.fbx` output (default: `blender` on `PATH`, or the macOS application). |
| `SCULTA_MCP_ROOT` | `sculta mcp` | Folders the server may read and write. |
| `SCULTA_MCP_LOG` | `sculta mcp` | JSONL session journal. |
| `SCULTA_MAX_FACES` | `sculta mcp` | Face limit. |
| `SCULTA_MAX_IMPORT_BYTES` | `sculta mcp` | Size limit of an imported file. |
| `SCULTA_OP_CACHE` | `sculta mcp` | Operation cache. |
| `SCULTA_BIND`, `SCULTA_WORKERS` | `sculta serve` | Address and worker count. |
| `SCULTA_ALLOW_HOSTS`, `SCULTA_ALLOW_ORIGINS` | `sculta serve` | Extra `Host` names and `Origin` values to accept, separated by commas. |
| `SCULTA_MAX_EVAL_SECONDS` | `sculta serve`, all MCP servers | Time limit of one call in seconds; `0` turns it off. Default: 60 for `serve`, off for MCP. |
| `SCULTA_BIN` | `sandbox/sculta.py`, `python/` | Path of the `sculta` program. |

## `mcp` and `serve`

- `sculta mcp [--root DIR]... [--log FILE] [--no-fs] [--max-faces N] [--max-import-bytes N] [--max-eval-seconds N]`
- `sculta serve [--bind 127.0.0.1:8080] [--workers 4] [--max-eval-seconds 60] [--allow-origin ORIGIN]... [--allow-host HOST]...`

See [MCP and HTTP](apis.md).

## Other programs

- `sculta-print`: `check`, `orient`, `export`, `fit`, `profiles`, `--mcp`.
- `sculta-cad`: `inspect-step`, `import-step`, `convert`, `cnc-check`, `fit`, `hardware`, `params`, `probe`, `--mcp`.
- `sculta-sheet`: `bend`, `materials`, `unfold`, `fold`, `mcp`.
- `sculta-fem`: `materials`, `check`, `mcp`.

```bash
sculta-cad fit 20 H7 g6
sculta-sheet bend 1.5 1.5 90
printf '{"name":"bracket","width":60,"depth":40,"thickness":1.5,"bend_radius":1.5,"flanges":[{"edge":"north","length":15}]}' > sheet.json
sculta-sheet unfold sheet.json flat.dxf
sculta-sheet fold sheet.json folded.step
printf 'units("mm")\nbar = box(100, 10, 10)\n' > bar.sculta
sculta eval --out bar.stl bar.sculta
sculta-fem check bar.stl alu6061 min_x max_x 0 0 -100
sculta-print check bar.sculta
sculta-cad inspect-step folded.step
```
