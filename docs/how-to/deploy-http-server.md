# How to run Sculta as an HTTP server

`sculta serve` is a small HTTP/1.1 server. It refuses file access from scripts, limits a script to 1,024 statements and a request to 16 MiB, and runs work on a bounded pool. It has no authentication and no TLS.

## Start it

<!-- doc-test: skip (runs until stopped; the test starts it for the blocks below) -->
```bash
sculta serve --bind 127.0.0.1:8080 --workers 4
```

`SCULTA_BIND` and `SCULTA_WORKERS` do the same.

<!-- doc-test: server -->
```bash
curl -fsS http://127.0.0.1:8080/health
```

The reply is `{"status":"ok","version":"0.7.0","workers":4}`.

## Evaluate a script and receive a file

`POST /v1/eval` with `format` `glb`, `obj`, `stl`, `3mf`, `step`, `png` or `svg` returns the file, with `X-Sculta-*` headers (`Exec-Ms`, `Watertight`, `NonManifold`, `Verts`, `Faces`).

<!-- doc-test: server -->
```bash
curl -fsS -D - http://127.0.0.1:8080/v1/eval \
  -H 'Content-Type: application/json' \
  -d '{"code": "p = box(40, 20, 6) | cut(cyl(5, 10)) | bevel(vertical, 1.5)", "unit": "mm", "strict": true, "format": "glb"}' \
  -o bracket.glb
```

With `"format": "json"` (the default) the reply holds `ok`, `elapsed_ms`, `text`, `parts`, `diff` and `warnings`; `"text"` returns the observation as plain text.

## Send meshes without disk access

`load("...")` reads only the names given in the request's `assets` map (base64). `POST /v1/process` cleans one mesh without a script:

<!-- doc-test: server -->
```bash
curl -fsS http://127.0.0.1:8080/v1/eval -H 'Content-Type: application/json' \
  -d '{"code": "p = sphere(1)", "format": "glb"}' -o input.glb
MESH_B64=$(base64 < input.glb | tr -d '\n')
curl -fsS http://127.0.0.1:8080/v1/eval -H 'Content-Type: application/json' \
  -d "{\"code\": \"p = load(\\\"input.glb\\\") | decimate(ratio=0.5)\", \"format\": \"glb\", \"assets\": {\"input.glb\": \"$MESH_B64\"}}" \
  -o lod.glb
curl -fsS http://127.0.0.1:8080/v1/process -H 'Content-Type: application/json' \
  -d "{\"asset_base64\": \"$MESH_B64\", \"input_format\": \"glb\", \"output_format\": \"glb\", \"center_z0\": true, \"decimate\": 0.5}" \
  -o cleaned.glb
```

## In production

- When more than `workers * 8` requests wait, the server answers `503`.
- Send `Content-Length`; chunked bodies get `501`.
- Put it behind a reverse proxy with TLS and authentication if it is reachable from outside.
- A crash in the engine answers `500`; the server keeps running.

## Docker

The [`Dockerfile`](../../Dockerfile) builds the program with Blood and runs `sculta serve` on port 8080. It has not been built on a test machine yet.

<!-- doc-test: skip (needs Docker) -->
```bash
docker build -t sculta .
docker run --rm -p 8080:8080 -e SCULTA_WORKERS=4 sculta
```

## Related

- [MCP and HTTP reference](../reference/apis.md)
- [Architecture](../explanation/architecture.md)
