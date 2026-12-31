# Contributing

This repository is a fork of [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) and its port to [Blood](https://github.com/anomalyco/blood). Report problems of the port in this repository's issues, with your Sculta version, the smallest script that shows the problem, what you expected and what happened. Feature ideas for the language itself belong to the [original project](https://github.com/wrong-nebula/sculta/issues).

## Build and test

You need Blood 0.0.26 (see [README.md](README.md#install)). Run from the repository root:

<!-- doc-test: skip (the full check, test and build run; CI runs them) -->
```bash
blood check
blood test src
blood lint src
blood build -o out/sculta --release
blood build -o out/sculta-print --release sculta.print.main
blood build -o out/sculta-cad --release sculta.cad.main
blood build -o out/sculta-sheet --release sculta.sheet.main
blood build -o out/sculta-fem --release sculta.fem.main
python tests/golden.py
python tests/docs_commands.py --bin out
python python/tests/test_sculta_api.py
```

`python scripts/build_small.py [ENTRY] [OUT]` makes the smaller programs that the installers and the release workflow ship. See [docs/size.md](docs/size.md) before adding code: it lists what weighs and which helpers (`sculta.sort.by`, `sculta.out.*`) keep it down.

`blood lint` reports `unwired_export` for functions that only tests or other programs call; ignore that one.

`tests/golden.py` compares what `out/sculta eval` answers for about 2,500 scripts with the recorded answers of the original Rust program. A new difference needs a fix, or a line with its reason in `tests/golden/differences.tsv` and then `python tests/golden.py --accept`.

`tests/docs_commands.py` runs the commands and scripts in the documentation with the programs in the folder given to `--bin`. A block that cannot run there needs a comment `<!-- doc-test: skip (reason) -->` on the line before it.

To compare with the Rust version, build [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta), build `sculta.parity.main` and run it with the Rust `sculta`, the Blood one and a folder of scripts. See [PROGRESS.md](PROGRESS.md) and [PORTING.md](PORTING.md).

The npm package (`lib/`, `bin/`, `wasm/`) has its own tests. Its module is built from `src/wasm` with Blood and LLVM's `wasm-ld`:

<!-- doc-test: skip (rebuilds the committed module; CI runs it) -->
```bash
npm run build:wasm
npm test
```

## Repository layout

- `src/core` — mesh kernel, booleans, operations, renderer, import and export
- `src/lang` — the `Sculta-Pipe` language
- `src/cli`, `src/mcp`, `src/server` — the `sculta` program
- `src/print`, `src/cad`, `src/sheet`, `src/fem` — the separate tools
- `src/wasm` — the WebAssembly module of the npm package
- `src/dev` — benchmarks, fuzzer and parity harness
- `tests/golden` — recorded answers of the original Rust program

## Rules

1. **Few dependencies.** The port uses the Blood standard library. Ask before adding a package.
2. **Compact MCP.** `sculta mcp` has exactly four tools: `eval`, `inspect`, `tx`, `export`. Rarely used operators are documented behind `inspect({ topic })`.
3. **Strict by default.** Strict mode rejects open, non-manifold, inside-out, non-finite and empty results and rolls back.
4. **Same behaviour as the original.** A difference from the Rust version needs a reason and a test.

## License

[MIT](LICENSE).
