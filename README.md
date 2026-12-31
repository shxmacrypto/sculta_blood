# Sculta (Blood version)

[![License: MIT](https://img.shields.io/badge/license-MIT-7ae08c)](LICENSE)

**3D modeling for AI agents.** Describe a part in a few lines of text and get a checked 3D model, a preview image and a CAD file. No Blender and no GPU needed.

This repository is a fork of [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) and a port of it from Rust to [Blood](https://github.com/anomalyco/blood). The Rust sources are no longer part of it: the original project has them, and the history here does up to commit `7d8270e`. The language, the design and the tools are the work of the original project.

This fork has **no releases yet**: you build it from source. The [`sculta-3d`](https://www.npmjs.com/package/sculta-3d) package on npm and the downloads on the original project's release page are the original Rust version, not this port.

<p align="center">
  <img src="assets/readme_quad_views.png" alt="A flange with five holes, rendered from the front, right, top and an angle" width="100%" />
</p>

## Why Sculta

- **Made for language models.** Scripts are short, and you pick edges by name (`top_rim`, `vertical`) instead of by number.
- **Mistakes don't slip through.** Every result is checked for gaps and broken edges. A step that fails is undone, with an error that says why.
- **The agent can see its work.** Each run reports size, volume and defects as text, and can render a preview image.
- **Small.** `sculta`, with the command line, the MCP server and the HTTP server in one file, is 4.0 MB for Windows x86-64 (the Rust one is 7.4 MB). See [docs/size.md](docs/size.md). Linux and macOS are not measured yet.
- **Fast.** The eight models of `bench/csg` take 0.65 of the time of the Rust version on Windows, start of the program included, and a preview image 0.57. One very large smooth mesh (a torus of 73,728 faces) is still about twice as slow, because its final check runs on one core.

## Install

You need [Blood 0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26) and Clang 16 or newer. Windows also needs `lld-link`, the MSVC C++ Build Tools and the Windows SDK. Blood runs on Linux x86-64 and arm64, macOS 15 or newer on Apple silicon, and Windows 10 or 11 on x86-64 (experimental in Blood).

Clone this repository, then run the script for your system from its root:

<!-- doc-test: skip (installs the programs; the install step of CI runs scripts/) -->
```sh
sh scripts/install.sh
```

<!-- doc-test: skip (installs the programs; the install step of CI runs scripts/) -->
```powershell
powershell -ExecutionPolicy Bypass -File scripts\install.ps1
```

The scripts check the Blood version, build the programs and copy them to `~/.local/bin` (Windows: `%LOCALAPPDATA%\Programs\Sculta\bin`). They do not change your `PATH`. With Python 3.8 or later they make the small build ([docs/size.md](docs/size.md)); without it, or with `SCULTA_BUILD=fast`, a larger one.

To build by hand:

<!-- doc-test: skip (a release build takes minutes; CI builds these) -->
```bash
blood build -o out/sculta --release
blood build -o out/sculta-print --release sculta.print.main
blood build -o out/sculta-cad --release sculta.cad.main
blood build -o out/sculta-sheet --release sculta.sheet.main
blood build -o out/sculta-fem --release sculta.fem.main
```

## First model

```bash
sculta eval --out flange.glb --render flange.png <<'EOF'
flange = box(4, 2, 0.4)
  | mat("steel", color=(0.55, 0.68, 0.85), metallic=0.9)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
EOF
```

## The programs

| Program | What it does |
|---|---|
| `sculta` | The modeler: command line, MCP server (`sculta mcp`) and HTTP server (`sculta serve`) |
| `sculta-print` | 3D printing checks, orientation and `.3mf` export |
| `sculta-cad` | STEP import, CNC checks, ISO fits, parametric scripts |
| `sculta-sheet` | Sheet metal: bends, flat patterns, folding |
| `sculta-fem` | Stress and displacement check of a part |

A copy of `sculta` named `sculta-mcp` or `sculta-server` starts that server directly.

## Connect your AI agent

Add `sculta` to any MCP client, such as Claude Code, Cursor or Codex:

```json
{
  "mcpServers": {
    "sculta": {
      "command": "/absolute/path/to/sculta",
      "args": ["mcp", "--root", "/path/to/project"]
    }
  }
}
```

`--root` keeps the agent's reads and writes inside your project folder.

There is also an [agent skill](skills/sculta/SKILL.md), a [setup guide an agent can follow](docs/agent-setup.md), a [guide for agents](AGENTS.md) and a [grammar for local models](grammar/sculta_pipe.gbnf).

## Use it from JavaScript

`lib/`, `bin/` and `wasm/` hold a package with no dependencies for Node.js 18 or newer, browsers and edge workers. Its WebAssembly module is written in Blood too (`src/wasm/`), 3.0 MB as committed (1.3 MB with gzip).

The committed `wasm/sculta.wasm` can be used as it is. To rebuild it you also need `wasm-ld` from LLVM:

<!-- doc-test: skip (rebuilds the committed module; CI runs it) -->
```bash
npm run build:wasm
npm test
```

See [How to embed sculta](docs/how-to/embed-wasm-js.md).

## Use the command line

```bash
echo 'part = box(2, 1, 0.5) | cut(cyl(0.2, 1))' > part.sculta
sculta spec                                    # the language on one page
sculta eval --out part.glb part.sculta         # build and check a model
sculta render --out part.png part.sculta       # preview image
sculta draw --out part.svg part.sculta         # drawing with dimensions
sculta lint part.sculta                        # find thin walls, gaps and overlaps
sculta inspect part.glb                        # measure an existing file
sculta convert part.glb -o part.step,part.3mf  # convert between formats
```

If a script has several parts, add `--scene` to export them all together.

## File formats

| Use | Formats |
|---|---|
| Web, games and AR | `.glb`, `.gltf`, `.usda`, `.usdz`, `.x3d`, `.wrl` |
| 3D printing and meshes | `.3mf`, `.stl`, `.obj`, `.ply`, `.off`, `.amf` |
| CAD and 2D | `.step`, `.dxf`, `.svg` |
| 3D editors and voxels | `.dae`, `.vox`, `.fbx`, `.blend` |

Most formats can be both read and written. The exceptions:

- `.dxf` and `.svg` are read as flat outlines and turned into solid shapes.
- `sculta` writes `.step`; reading it needs `sculta-cad`.
- Writing `.fbx` needs Blender, and `.blend` needs it both ways. The Blender bridge and `.gltf` output are not yet tested in this port.

See the [full format table](docs/reference/language-and-formats.md#export-and-import-formats).

## How this port differs from the Rust version

The same script gives the same solid, with these differences:

- Booleans split flat faces differently, so face and vertex counts can differ (for example 276 faces against 272).
- Planes of equal area can be listed in another order, and so can the lines of an SVG drawing.
- PNG previews and `.glb` files differ in byte size. Rendered pixels differ by 0.005 to 0.10 of 255 on average.
- The sampled wall thickness can differ slightly.
- Some nearly touching cuts that Rust refuses are solved.
- A face whose own sides cross, such as `sweep(..., twist=180)` over one straight step, is refused as a self-intersection; Rust notices it only sometimes. Two more kinds of self-crossing parts that Rust accepts are refused (`src/lang/crossing_tests.blood`).
- A zero scale such as `inst(..., scale=(1,0,2))` is refused.
- Cutting a subdivided 9-sided cone (`cone(0.4, 0.6, 2, segs=9) | subsurf(1)`) with a thin box loses volume. This is an open bug.
- Previews are PNG only; the Rust version's optional JPEG build is not ported.
- `sculta mcp` and `sculta serve` run each engine call in a child process, so a crash in the engine gives an error reply (MCP `-32603`, HTTP `500`) and the server keeps running. The HTTP server gives up on a client that does not read its reply within 15 seconds.
- `sculta serve` refuses requests whose `Host` or `Origin` is not local (`--allow-host`, `--allow-origin`) and stops a script after 60 seconds (`--max-eval-seconds`). Importers refuse a face with more than 16,384 corners.
- Some extreme bevel and boolean inputs found by fuzzing run out of memory or give a non-finite result. Fixes are in progress.
- `sculta-print` gives another verdict on 3 of 894 scripts, where the kernel builds another mesh.

On 1,397 test scripts, 28 results really differ from the Rust version; [PROGRESS.md](PROGRESS.md) lists the reasons.

## Documentation

- [Build your first part](docs/tutorials/first-part.md)
- [Connect AI agents](docs/how-to/connect-ai-agents.md)
- [Work with units and clean up existing meshes](docs/how-to/units-and-mesh-processing.md)
- [Run it as a server or in Docker](docs/how-to/deploy-http-server.md)
- Reference: [language and formats](docs/reference/language-and-formats.md), [command line](docs/reference/cli.md), [MCP and HTTP](docs/reference/apis.md)
- Background: [why Sculta exists](docs/explanation/why-sculta.md), [architecture](docs/explanation/architecture.md)

The benchmark and verification reports in `docs/` were measured on the original Rust version.

## Contributing

See the [contributor guide](CONTRIBUTING.md) and the [roadmap](ROADMAP.md). Matters of the original design or language belong to the [original project](https://github.com/wrong-nebula/sculta/issues).

## License and credit

[MIT](LICENSE). Sculta was created by the authors of [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta); this fork keeps their licence and copyright notice.
