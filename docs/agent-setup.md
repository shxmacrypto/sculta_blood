# Set up Sculta for the person you work with

You are a coding agent with a shell, and the person is in this chat. Sculta is a headless 3D polyhedral modeling engine with strict watertightness checks, a 4-tool MCP server and a preview renderer that needs no GPU. This is its Blood port, which has no releases: it is built from source. Follow these steps in order, and run each **Check** before moving on.

**Check you have all of it.** This file has six numbered steps, and its last line is `End of setup file.` If you see fewer steps or no such line, you were given a summary or a truncated copy. Do not start; read the file in full first.

## Rules for you

- Never modify shell profiles or agent/IDE config files without asking the person first and showing the exact change.
- Never silently install toolchains (Blood, Clang, Visual Studio Build Tools). Check what is installed and ask before installing anything.
- Do not rely on `cd` persisting between shell calls; pass explicit paths or chain commands in one call.
- Never pass `--no-strict` or work around a failed invariant check to make a smoke test pass. On an error, stop that step and show the person the exact output.
- Write smoke-test files into `/tmp/sculta-setup-check`, not the person's project, and clean them up when asked.
- If a step waits on the person (for example restarting their MCP client), finish the other steps first and list what is waiting.

---

## 1. Ask the person, all at once

1. **Integration:** MCP server (`sculta mcp`), command line (`sculta`), or both?
2. **Client configuration** (for MCP or agent skills): Claude Code, Cursor, Codex, Antigravity, or print the snippet only?
3. **Default model unit:** `mm` (3D printing and mechanical CAD) or `m` (glTF, web, games)?
4. **Extra tools:** any of `sculta-print`, `sculta-cad`, `sculta-sheet`, `sculta-fem`?

---

## 2. Check what is already installed

<!-- doc-test: skip (looks at the person's machine) -->
```sh
command -v sculta && sculta --version || true
command -v blood && blood --version || true
command -v clang && clang --version || true
command -v git && git --version || true
```

**Check:**
- If `sculta` is already there, report its version and path and ask whether to keep it or rebuild.
- A build needs `blood 0.0.26`, Clang 16 or newer and `git`. On Windows it also needs `lld-link`, the MSVC C++ Build Tools and the Windows SDK. Blood comes from <https://github.com/anomalyco/blood/releases/tag/v0.0.26>. Ask before installing any of these.

---

## 3. Build and install Sculta

Ask where to clone this repository (suggest `~/src/sculta`). If that folder exists, ask before touching it. Then, from the root of the clone:

<!-- doc-test: skip (installs the programs; the install step of CI runs scripts/) -->
```sh
sh scripts/install.sh
```

On Windows:

<!-- doc-test: skip (installs the programs; the install step of CI runs scripts/) -->
```powershell
powershell -ExecutionPolicy Bypass -File scripts\install.ps1
```

The programs land in `~/.local/bin` (Windows: `%LOCALAPPDATA%\Programs\Sculta\bin`). Use full paths in later steps unless the person wants that folder on `PATH`.

**Check:**

```bash
sculta --version
sculta spec | head -n 3
```

Prints `sculta 0.7.0` and the `Sculta-Pipe` header.

---

## 4. Wire up the MCP server (if requested)

The server has **4 tools**: `eval`, `inspect`, `tx`, `export`. Command: the absolute path of `sculta`; arguments: `mcp --root /path/to/project` (the root confines reads and writes to the project).

Show the exact snippet and wait for approval before editing any file:

- **Generic MCP JSON** (Cursor `.cursor/mcp.json`, Antigravity, Windsurf, Claude Desktop):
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
- **Claude Code CLI** (ask before running):
  <!-- doc-test: skip (changes the person's Claude Code configuration) -->
  ```sh
  claude mcp add sculta -- /absolute/path/to/sculta mcp --root /path/to/project
  ```
- **Codex (`~/.codex/config.toml`)** (ask before editing):
  ```toml
  [mcp_servers.sculta]
  command = "/absolute/path/to/sculta"
  args = ["mcp", "--root", "/path/to/project"]
  ```

**Check:** probe the server without touching the person's IDE:

```bash
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
  | sculta mcp
```

The second line lists `eval`, `inspect`, `tx` and `export`. Tell the person if their client needs a restart.

---

## 5. Install the agent skill (optional)

Ask whether they want [`skills/sculta/SKILL.md`](../skills/sculta/SKILL.md) installed, in the project (`.agents/skills/sculta/`) or for their user (needs approval, it is outside the workspace). Copy it from the clone:

<!-- doc-test: skip (needs the clone and the person's choice of folder) -->
```sh
mkdir -p .agents/skills/sculta
cp ~/src/sculta/skills/sculta/SKILL.md .agents/skills/sculta/SKILL.md
```

**Check:** `head -n 5 .agents/skills/sculta/SKILL.md` shows `name: sculta`.

---

## 6. Run an end-to-end smoke test

Use `units("mm")` and dimensions ten times larger if the person picked millimetres.

```bash
mkdir -p sculta-setup-check
sculta eval --strict \
  --out sculta-setup-check/flange.glb \
  --render sculta-setup-check/flange.png \
  --draw sculta-setup-check/flange.svg <<'EOF'
flange = box(4, 2, 0.4)
  | mat("steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
features(flange)
EOF
sculta inspect sculta-setup-check/flange.glb
```

**Check:**
1. Exit code is `0` and the output contains `WT=ok`, `NM=0`, `B=0`, `g=5`, `loops=6`, `planes(6):` and `cylinders(5):`.
2. `ls -l sculta-setup-check` shows three non-empty files.
3. Report to the person: version, paths, MCP and skill configuration, test results, and anything waiting on them. Offer to delete the check folder after they look at the preview.

End of setup file.
