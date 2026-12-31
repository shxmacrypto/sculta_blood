# MCP, HTTP and JavaScript reference

## MCP stdio JSON-RPC 2.0 API

- **Program**: `sculta mcp` (or a copy of `sculta` named `sculta-mcp`).
- **Transport**: newline-delimited JSON-RPC 2.0 over stdin/stdout.
- **Frame limit**: a single request line larger than 16 MiB is rejected with JSON-RPC error `-32600`; the rest of the line is drained and the session stays usable.
- **Protocol version**: `"2024-11-05"`.
- **Server identity**: `{ "name": "sculta-mcp", "version": "0.7.0" }`.
- **Supported methods**: `initialize`, `ping`, `tools/list`, `tools/call`.
- **Engine crashes**: each call runs in a child process. A crash answers `-32603` and the server replays the session.
- **Time limit (opt-in)**: `sculta mcp --max-eval-seconds N` or `SCULTA_MAX_EVAL_SECONDS` stops a call that runs longer, answers `-32603` and keeps the session as it was before the call. It is off by default. The other tool servers (`sculta-print`, `sculta-cad`, `sculta-sheet`, `sculta-fem`) read the variable only.
- **Unreadable input**: a line that is not JSON or not UTF-8 answers `-32700`; the session stays usable.
- **File-access roots (opt-in)**: start the server with `--root DIR` (repeatable) or `SCULTA_MCP_ROOT=DIR[:DIR]` to confine `eval.out`, `export.path`/`paths`, and `load()`/`import()` files to those folders. Symlinks (including dangling links) are resolved and `..` is collapsed before the check; a request with any path outside the roots is refused whole, before anything is written. Without a root the server is unrestricted. `sculta mcp`, `sculta-print --mcp` and `sculta-cad --mcp` exit 2 when a root is blank, a `--root` has no folder, or a root is not an existing folder. Recommended whenever an agent can be steered by untrusted content.
- **Relative paths** in `sculta mcp` resolve from the launch folder if it is inside any configured root. When launched outside all configured roots, the server uses the first root for exports and imports. For example, `out: ["b.glb"]` writes `<first-root>/b.glb`.
- **Session journals** set via `--log` or `SCULTA_MCP_LOG` keep relative paths anchored to the launch folder. If a write fails, the server warns once on stderr and keeps trying to log later calls.
- **Same roots for `sculta-print --mcp` and `sculta-cad --mcp`**: both accept the same `--root DIR` / `SCULTA_MCP_ROOT` and apply it to every file a tool reads or writes: `input` files, `out` and `heatmap_out`, and `load()`/`import()` inside scripts. Any argument after `--mcp` other than `--root` is a usage error (exit 2), so a typo cannot start an unrestricted server.

### MCP tools

| Tool | Arguments | Defaults / behavior |
| --- | --- | --- |
| `eval` | `{ code: string, strict?: boolean, out?: string[], part?: string, scene?: boolean, size?: integer, view?: "quad" \| "front" \| "back" \| "right" \| "left" \| "top" \| "iso", mode?: "shaded" \| "section" \| "wire" \| "scale", inline?: boolean }` | Runs `Sculta-Pipe` as one transaction: an error, or a strict failure (`strict` defaults to `true`), restores the earlier scene. Scalars stay defined for later calls and follow `tx`; mesh variables that start with `_` exist only within their script. The tool description includes the language spec. `out` exports or renders to each path in the same call, and PNGs are also returned inline unless `inline: false`. `scene: true` covers every named part. `size`, `view` and `mode` apply to PNG previews. |
| `inspect` | `{ topic?: "deform" \| "curves" \| "uv" \| "normals" \| "remesh" \| "scene", part?: string, lint?: boolean }` | With no `topic`, `part`, or `lint`, returns compact scene state, invariants, and tags. `part` returns that part's compiled features. `lint: true` runs Layer A craftsmanship checks and the pairwise contact graph. With `topic`, returns the domain specification for that topic. |
| `tx` | `{ action: "checkpoint" \| "rollback" \| "undo" \| "reset", tag?: string }` | `tag` defaults to `"default"`. Mutates or restores O(1) `Arc<PolyMesh>` scene snapshots (including scalar variables and `Scene.unit`). |
| `export` | `{ path?: string, paths?: string[], part?: string, scene?: boolean, size?: integer, view?: "quad" \| "front" \| "back" \| "right" \| "left" \| "top" \| "iso", mode?: "shaded" \| "section" \| "wire" \| "scale", inline?: boolean }` | Writes `.glb`, `.step`, `.3mf`, `.stl`, `.obj`, `.svg`, `.blend` (needs a local Blender) or `.png`. Give `path` or a non-empty `paths`; otherwise the call fails with `ERR: missing 'path' or non-empty 'paths'`. `scene: true` includes every named part. For PNGs, `size` defaults to `512`, `view` picks the camera, `mode` the render style, and `inline: false` leaves the image out of the reply. If one path of a batch fails, the reply lists the files already written and later paths are skipped. |

The server rejects unknown arguments and incorrect types before executing the tool. For example, `"scene": "true"` returns `ERR: 'scene' must be a boolean, got "true"`. Omit optional settings or pass `null` to use their defaults. For exports, choose either a named `part` or `scene: true`. A failed argument check leaves the scene and output files unchanged.

## JavaScript / TypeScript / Edge WASM API

This is the API of the package in `lib/`, the same as the original project's. Its WebAssembly module is built from `src/wasm` with Blood (`npm run build:wasm`), and a trap throws a `WebAssembly.RuntimeError` whose message starts with `SCULTA_WASM_TRAP:`. The package is named `sculta-blood` and is not on npm yet; `sculta-3d` there is the original project's release.

Zero runtime dependencies and zero top-level `node:*` imports.

### Package entry points (`package.json` `exports`)

| Import / Condition | Target | Behavior |
| --- | --- | --- |
| `"sculta-blood"` (`workerd`) | `lib/workerd.mjs` | Zero-boilerplate Cloudflare Workers entry; statically imports `../wasm/sculta.wasm`. |
| `"sculta-blood"` (`edge-light`, `fastly`, `browser`) or `"sculta-blood/edge"` | `lib/edge.mjs` | Pure Web-standard loader (zero `node:*` references); accepts `WebAssembly.Module`, `Response`, `Uint8Array`, or URL. |
| `"sculta-blood"` (`node`, `default`) | `lib/index.mjs` | Universal entry with lazy local-file loader for Node.js (`>=18`), Bun, and Deno. |
| `"sculta-blood/sculta.wasm"` / `"sculta-blood/wasm"` | `wasm/sculta.wasm` | Prebuilt `wasm32-unknown-unknown` module (`lib/wasm.d.ts` typed as `WebAssembly.Module`). |

### Top-level functions

| Function | Signature | Return type |
| --- | --- | --- |
| `loadSculta` | `loadSculta(wasmSource?: WasmSource, opts?: LoadScultaOptions)` | `Promise<ScultaEngine>` |
| `evalPipe` | `evalPipe(code: string, opts?: EvalOptions)` | `Promise<ScultaObservation>` |
| `exportMesh` | `exportMesh(code: string, format?: "glb" \| "step" \| "stp" \| "3mf" \| "stl" \| "obj" \| "svg" \| "png", opts?: ExportOptions)` | `Promise<Uint8Array>` |
| `renderPng` | `renderPng(code: string, size?: number, opts?: ExportOptions)` | `Promise<Uint8Array>` |
| `drawSvg` | `drawSvg(code: string, opts?: ExportOptions)` | `Promise<string>` |
| `getSpec` | `getSpec(opts?: SpecOptions)` | `Promise<string>` |
| `getSpecTopic` | `getSpecTopic(topic: string, opts?: TopicOptions)` | `Promise<string>` |

### Transparent renders

A session can also render a cutout for compositing:

```js
import { loadSculta } from "sculta-blood";

const session = (await loadSculta()).createSession();
session.eval(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`);
const cutout = session.exportViewPngBytes({ view: "top", transparent: true, labels: false });
session.free();
```

`transparent: true` writes RGBA pixels on an empty background. `labels: false` removes the view names and dividers and centres the model. Both work for one part or, with `scene: true`, for the whole scene.

### Exported TypeScript types (`lib/index.d.ts`)

- `WasmSource`: `WebAssembly.Module | WebAssembly.Instance | ScultaEngine | ArrayBuffer | ArrayBufferView | Response | URL | string` (or a `Promise` resolving to any of those).
- `LoadScultaOptions`: `{ fresh?: boolean }` (`fresh: true` creates a new `WebAssembly.Instance` instead of reusing the cached engine).
- `SessionEvalOptions`: `{ dialect?: ScultaDialect; strict?: boolean; unit?: ScultaUnit | string }` (`strict` defaults to `true`, `dialect` defaults to `"pipe"`).
- `EvalOptions extends SessionEvalOptions`: adds `{ wasm?: WasmSource }`.
- `ExportOptions extends EvalOptions`: adds `{ part?: string; size?: number }`.
- `EngineSpecOptions`: `{ dialect?: ScultaDialect; gbnf?: boolean }`; `SpecOptions extends EngineSpecOptions` adds `{ wasm?: WasmSource }`.
- `TopicOptions`: `{ wasm?: WasmSource }`.
- `ScultaObservation`: `{ ok: boolean; elapsed_ms: number; parts: Record<string, ScultaInvariants>; diff: string; warnings: string[]; text: string }`.
- `ScultaInvariants`: `{ verts, edges, faces, tris, watertight, non_manifold_edges, boundary_edges, euler, genus, consistent_winding, degenerate_faces, nan_verts, components, signed_volume, volume, surface_area, bbox_min, bbox_max, size, tags }`.

### `ScultaEngine`, `ScultaSession`, and isolate trap recovery

- `engine.spec(opts?: EngineSpecOptions): string`: returns the compiled language specification or GBNF grammar.
- `engine.specTopic(topic: string): string`: returns the domain specification for `"deform"`, `"curves"`, `"uv"` / `"normals"`, `"remesh"`, or `"scene"`.
- `engine.createSession(): ScultaSession`: allocates a stateful WASM scene session.
- `session.setUnit(unit: ScultaUnit | string): string`: sets the session model unit (`m|cm|mm|um|in|ft`).
- `session.eval(code: string, opts?: SessionEvalOptions): ScultaObservation`: evaluates code against the persistent scene.
- `session.inspect(): ScultaObservation`: returns the current scene observation without mutating state.
- `session.tx(action: "checkpoint" | "rollback" | "undo" | "reset", tag?: string): string`: manages O(1) scene snapshots.
- `session.exportBytes(format, opts?: { part?: string; size?: number }): Uint8Array`: exports a single part or visual render.
- `session.exportSceneBytes(): Uint8Array`: exports all named parts as a multi-node `.glb` scene graph.
- `session.invariants(part?: string): ScultaInvariants`: returns structured invariants for the specified or last-modified part.
- `session.free(): void`: releases the WASM-allocated session handle.
- **Trap recovery:** If any WASM call throws `WebAssembly.RuntimeError` (e.g. out-of-memory), `ScultaEngine` automatically evicts itself from internal caches so subsequent calls instantiate a clean `WebAssembly.Instance`.

## HTTP/1.1 API (`sculta serve`)

Start it with `sculta serve`.

### Configuration

| CLI flag | Environment variable | Default | Constraints |
| --- | --- | --- | --- |
| `--bind`, `-b` | `SCULTA_BIND` | `127.0.0.1:8080` (the `Dockerfile` sets `0.0.0.0:8080`) | TCP `host:port` bind address. |
| `--workers`, `-w` | `SCULTA_WORKERS` | `available_parallelism().clamp(1, 8)` | Clamped to `1..=64`. |
| `--max-eval-seconds` | `SCULTA_MAX_EVAL_SECONDS` | `60` | Time limit of one script or mesh request. `0` turns it off. |
| `--allow-host` (repeatable) | `SCULTA_ALLOW_HOSTS` (commas) | None | Extra names accepted in `Host`. |
| `--allow-origin` (repeatable) | `SCULTA_ALLOW_ORIGINS` (commas) | None | Extra origins accepted in `Origin`, such as `https://app.example.com`. |

Local names (`localhost`, `127.0.0.1`, `[::1]`) and the host given with `--bind` are always accepted. When the server listens on all interfaces, any IP address is accepted in `Host`, but not in `Origin`. A request without `Origin` is accepted. The server sends no CORS headers.

### Routes

| Method and path | Request | Response |
| --- | --- | --- |
| `GET /health` | None | `200 OK` JSON: `{"status":"ok","version":"0.7.0","workers":N}` |
| `GET /spec` | Optional query `gbnf=1`, `dialect=compact`, or `topic=<name>` | `200 OK` `text/plain; charset=utf-8` |
| `POST /v1/eval` | JSON `{ code, strict?, dialect?, format?, size?, part?, unit?, assets? }` | `format="json"` (default) returns JSON (`ok`, `elapsed_ms`, `text`, `parts`, `diff`, `warnings`); `format="text"` returns `text/plain`; `glb`, `obj`, `stl`, `3mf`, `step`/`stp`, `png`, `svg` return binary + `X-Sculta-*` headers. |
| `POST /v1/process` | JSON `{ asset_base64, input_format?, output_format?, size?, yup?, scale?, center_z0?, decimate?, target_faces?, unit? }` | `scale` accepts a uniform number or `[sx, sy, sz]`; `target_faces` works with or without `decimate`. Returns binary mesh/render (`output_format` defaults to `"glb"`) + `X-Sculta-*` headers. |

### Binary response headers

- `X-Sculta-Exec-Ms`: execution duration in milliseconds.
- `X-Sculta-Watertight`: `true` or `false`.
- `X-Sculta-NonManifold`: integer count of non-manifold edges.
- `X-Sculta-Verts`: integer vertex count.
- `X-Sculta-Faces`: integer face count.

### Hardcoded limits and error status codes

| Limit / guard | Value | HTTP status on violation |
| --- | --- | --- |
| Host filesystem access | `scene.allow_fs_import = false` (assets via base64 only) | `422 Unprocessable Entity` |
| Max statements per request | `scene.max_statements = 1_024` | `422 Unprocessable Entity` |
| Max request body size | `16 MiB` | `413 Payload Too Large` |
| Max header line / header count | `16 KiB` per line, `128` lines, `64` unique headers | `431 Request Header Fields Too Large` |
| Chunked request bodies | Rejected (`Content-Length` required) | `501 Not Implemented` |
| `Host` or `Origin` not allowed | See [Configuration](#configuration) | `403 Forbidden` |
| Worker queue capacity | `workers * 8` waiting requests | `503 Service Unavailable` with `Retry-After` |
| Time to send the request | `10` seconds for the head, `15` for the body | Connection closed |
| Time to read the reply | `15` seconds | Connection closed |
| Open connections | `512`; the oldest one that is not being worked on makes room | Connection closed |
| Time per script | `--max-eval-seconds` (`60` seconds) | `504 Gateway Timeout` |
| Corners per imported face | `16,384` | `422 Unprocessable Entity` |
| Engine crash | The engine runs in a child process | `500 Internal Server Error` |
