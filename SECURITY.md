# Security Policy

This is a fork and Blood port of [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta). It has no releases yet.

## Reporting a vulnerability

Please **do not** open a public issue for a security vulnerability. Report it privately with GitHub's Private Vulnerability Reporting, from the **Security** tab of this repository. If the problem is also in the original Rust version, report it to the original project the same way.

Say which program is affected (`sculta`, `sculta mcp`, `sculta serve`, `sculta-cad`, `sculta-print`, `sculta-sheet`, `sculta-fem`), how to reproduce it, and what an attacker gains.

## Hardening defaults for agents and servers

- **MCP file access:** start `sculta mcp`, `sculta-cad --mcp`, `sculta-print --mcp` and `sculta-fem mcp` with `--root <project-dir>` (repeatable) or `SCULTA_MCP_ROOT` whenever an agent may process untrusted input.
- **Command line:** pass `--no-fs` or `--fs-root <dir>` when you evaluate an untrusted script.
- **HTTP server:** `sculta serve` refuses file access from scripts. It has no authentication and no TLS, so keep it on `127.0.0.1` or behind a proxy that adds both. It refuses requests whose `Host` or `Origin` is not local unless you name them with `--allow-host` or `--allow-origin`, and stops a script after 60 seconds (`--max-eval-seconds`). With Docker, publish the port as `-p 127.0.0.1:8080:8080`.
- **Toolchain:** Blood is pre-alpha. The install scripts check the Blood version, not the toolchain's signature: download Blood from its own release page and compare the archive with its `SHA256SUMS.txt`.
