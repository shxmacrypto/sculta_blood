# Architecture

Sculta is one geometry and language core with thin surfaces around it: a command line, an MCP server, an HTTP server and a WebAssembly package. The same script gives the same geometry through each. This page describes the Blood port; the Rust sources of the [original project](https://github.com/wrong-nebula/sculta) are the reference it follows.

## Layout

| Folder | Content |
|---|---|
| `src/core` | `f64` polyhedral meshes, face and edge selectors, booleans, operations, `Scene` with transactions, invariants, renderer, units, import and export |
| `src/lang` | `Sculta-Pipe` and `Sculta-DSL` parsers, evaluator, language reference |
| `src/cli`, `src/mcp`, `src/server` | the `sculta` program: commands, `sculta mcp`, `sculta serve` |
| `src/print`, `src/cad`, `src/sheet`, `src/fem` | separate tools, each with a command line and an MCP server |
| `src/wasm` | the WebAssembly module behind the JavaScript package in `lib/` and `bin/` |
| `src/dev` | benchmarks, fuzzer, parity harness |

## One evaluation

1. **Parse** the script into operations on a `Scene`.
2. **Snapshot**: the scene keeps its parts behind shared pointers, so a snapshot copies no mesh data.
3. **Execute**: each operation replaces only the part it changes. Booleans work on the faces near the tool where they can, and carry semantic tags (`top`, `bottom`, `hole`, `bevel`, `side`).
4. **Check** watertightness, non-manifold and boundary edges, winding, finite vertices, degenerate faces and volume.
5. **Commit or roll back**: a strict failure or an error restores the previous geometry, scalars and unit. Otherwise a short delta is printed.

## Servers and crashes

Blood 0.0.26 cannot catch a trap inside a process. `sculta mcp` and `sculta serve` therefore run the engine in a child process. When the child dies, the request gets an error and the server starts a new child; the MCP server replays the session's earlier calls first.

## Progressive disclosure

The MCP tools carry only the core language in their descriptions. Deformers, curves, UVs, remeshing and scene graphs are fetched with `inspect({ topic })` when needed.

## Units

Coordinates are unitless numbers in a right-handed Z-up frame. `Scene.unit` (metres by default) travels with the geometry and is applied at export: `.3mf` and `.step` declare it, `.glb` is scaled to metres and turned to Y-up, `.stl` and `.obj` keep raw numbers.

## Related

- [Why Sculta exists](why-sculta.md)
- [MCP and HTTP reference](../reference/apis.md)
