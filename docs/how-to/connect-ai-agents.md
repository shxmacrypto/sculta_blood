# How to connect AI agents (MCP, command line, grammar, sandboxes)

## Option A: MCP (recommended)

`sculta mcp` is a stdio JSON-RPC 2.0 server (protocol `2024-11-05`) with four tools: `eval`, `inspect`, `tx`, `export`.

Add it to your client configuration (`.mcp.json` for Claude Code, `.cursor/mcp.json` for Cursor, Antigravity `mcp_config.json`, Codex):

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

Check that it answers:

```bash
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
  | sculta mcp
```

The reply to `id: 2` lists the four tools. `.blend` export works when Blender is installed.

## Short sessions

1. **Batch whole parts into one or two `eval` calls** with `{"code": "...", "strict": true}`. Scalars persist across calls, `def` macros and comprehensions avoid repetition, `_`-prefixed meshes stay local, and `del("name")` removes a part. A failing statement rolls back geometry and scalars.
2. **Checkpoint only before exploratory edits:** `tx` with `{"action": "checkpoint", "tag": "base"}`, then `rollback` or `undo`.
3. **Load rare operators on demand** with `inspect` and a `topic`: `deform`, `curves`, `uv`, `remesh`, `scene`.
4. **Preview once, then export:** `export` with `{"path": "preview.png", "scene": true}`, then `{"path": "scene.glb", "scene": true}`.

## Option B: an agent with a shell

Give the agent [`skills/sculta/SKILL.md`](../../skills/sculta/SKILL.md). It reads the language once with `sculta spec` and runs scripts with `sculta eval --strict`. Exit code `0` is valid geometry, `3` a failed invariant.

## Option C: sandboxes without a network

Build `sculta` for the sandbox's system, then upload it with [`sandbox/sculta.py`](../../sandbox/sculta.py) and `SKILL.md`. No ready-made archive is published by this fork.

<!-- doc-test: skip (needs a sandbox with /mnt/data) -->
```python
import os, sys
os.environ["SCULTA_BIN"] = "/mnt/data/sculta"
sys.path.insert(0, "/mnt/data")
import sculta

print(sculta.eval_pipe("flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))", out="/mnt/data/flange.glb"))
```

## Option D: constrain a local model with the grammar

```bash
sculta spec --gbnf > sculta_pipe.gbnf
```

Pass the file to your sampler, for example `--grammar-file sculta_pipe.gbnf` in `llama-server`.

## Related

- [MCP and HTTP reference](../reference/apis.md)
- [Language and formats](../reference/language-and-formats.md)
