# Removing `crates/`

The repository already checks, builds and tests without the Rust sources. Removing them is one commit, made when the owner decides that the port is good enough.

1. `git rm -r crates Cargo.toml Cargo.lock clippy.toml`
2. `git apply docs/remove-crates.patch` (the CI job for Rust, and the wording in README, CONTRIBUTING and llms.txt).
3. The commit named in the new README text is the last one that changed `crates/`. Check it with `git log -1 --format=%h -- crates` before step 1.
4. Decide about the files that edit Rust source and cannot work with the port: `bench/autoresearch_runner.py`, `bench/colab_autoresearch*.py`, `bench/run_track5_export_io.py` and `notebooks/sculta_autoresearch*_colab.ipynb`.
5. Delete `docs/remove-crates.patch` and this file.

What stays in place of the Rust tests: [rust-test-coverage.md](rust-test-coverage.md) and the recorded answers in `tests/golden`, checked with `python tests/golden.py`.

`PORTING.md`, `PROGRESS.md`, `ROADMAP.md` and `contribute/` still name paths under `crates/`. They are history.
