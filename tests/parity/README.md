# Parity harness

Compares the Rust reference with the Blood port. Run from the repository root.

```bash
source env.sh
blood build sculta.parity.main -o out/parity.exe
REF=C:/Users/you/AppData/Local/sculta-ref/sculta.exe
out/parity.exe $REF out/sculta.exe tests/parity/scripts            # answers of eval --json
out/parity.exe --files $REF out/sculta.exe tests/parity/scripts    # glb stl obj 3mf step
out/parity.exe --time $REF out/sculta.exe tests/parity/scripts     # medians, ratio, exe size
```

A fourth argument filters script names (`bool_`, `err_extrude`). The list goes to `out/parity.txt`.
Exit status: 0 same, 1 differences, 2 the harness could not run.

A script is `<area>_<what>.sculta`. Its first line may be `#! <eval flags>` (`#! --unit mm`) or
`#cmd <arguments>` to run another command instead (`#cmd spec --topic uv`).

To see the harness fail on purpose, build the mutant, which appends one part to every script:

```bash
blood build sculta.parity.mutant.main -o out/parity-mutant.exe
SCULTA_REF=$REF out/parity.exe $REF out/parity-mutant.exe tests/parity/scripts xform_
```
