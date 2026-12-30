# Sculta documentation

This is the Blood port of [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta). One program, `sculta`, holds the command line, the MCP server (`sculta mcp`) and the HTTP server (`sculta serve`); `sculta-print`, `sculta-cad`, `sculta-sheet` and `sculta-fem` are separate tools. A WebAssembly package lives in `lib/` and `wasm/`.

## Choose a starting point

| If you want to... | Start here |
| --- | --- |
| Let a coding agent install and verify Sculta for you | [Agent-driven setup runbook (`docs/agent-setup.md`)](agent-setup.md) |
| Build and verify your first 3D part from scratch | [Tutorial: Build your first watertight part](tutorials/first-part.md) |
| Connect Claude Code, Cursor, Codex, ChatGPT VM, or a local LLM | [How to connect AI agents (MCP, CLI, GBNF, and Sandboxes)](how-to/connect-ai-agents.md) |
| Use the WebAssembly package in JavaScript | [How to embed sculta in JS, Edge, and Browsers](how-to/embed-wasm-js.md) |
| Run the HTTP server, alone or in Docker | [How to run Sculta as a server](how-to/deploy-http-server.md) |
| Model in millimeters/inches or clean up existing meshes | [How to work with units and process existing meshes](how-to/units-and-mesh-processing.md) |
| Look up CLI flags, exit codes and environment variables | [Reference: command line](reference/cli.md) |
| Look up `Sculta-Pipe`, `Sculta-DSL`, spec topics, and formats | [Reference: Language, units, and formats](reference/language-and-formats.md) |
| Look up MCP tools and HTTP endpoints | [Reference: MCP and HTTP](reference/apis.md) |
| Understand why Sculta uses polyhedral invariants and strict budgets | [Explanation: Why Sculta exists](explanation/why-sculta.md) |
| Understand the layout and the transactional kernel | [Explanation: Architecture](explanation/architecture.md) |

## Agent entry points

Files written for coding agents:

- [`docs/agent-setup.md`](agent-setup.md): Self-contained interactive setup runbook for coding agents (with truncation guard and per-step checks).
- [`skills/sculta/SKILL.md`](../skills/sculta/SKILL.md): Drop-in agent skill with six smoke-tested `Sculta-Pipe` recipes.
- [`AGENTS.md`](../AGENTS.md): Compact agent workflow rules and CLI/MCP invocation guide.
- [`llms.txt`](../llms.txt): Self-contained machine-readable language cheat sheet and repository index.
- [`grammar/sculta_pipe.gbnf`](../grammar/sculta_pipe.gbnf): Formal GBNF grammar for constrained local-LLM decoding.

## Contributor docs and blueprints

- [`CONTRIBUTING.md`](../CONTRIBUTING.md): Build, test and the rules of the port.
- [`ROADMAP.md`](../ROADMAP.md): Project roadmap and milestone status.
- [`contribute/README.md`](../contribute/README.md): Design blueprints for planned opt-in addons (`sculta-print`, `sculta-ue`, craftsmanship, retopology feasibility).

## Reports on the original Rust version

These were measured on the original Rust version, not on this port:

- [Benchmarks: all result tables](BENCHMARKS.md)
- [Extended Benchmark Report (12 models across 10 labs)](EXTENDED_BENCHMARK_REPORT.md)
- [Independent Automated Verification Report](VERIFICATION_REPORT.md)
- [Phase 1.1: Blender 5.3 Architecture Audit](PHASE1_ARCHITECTURE_AUDIT.md)
- [Phase 1.2: Headless Blender Baseline Report](PHASE1_BASELINE_REPORT.md)
- [Phase 2.4: Command Language Ablation](PHASE2_LANGUAGE_ABLATION.md)
- [Autoresearch Hill-Climb Log](AUTORESEARCH_HILLCLIMB.md)
- [Interactive HTML Showcase (`docs/showcase.html`)](showcase.html)
