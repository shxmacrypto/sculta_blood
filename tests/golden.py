#!/usr/bin/env python3
"""Recorded answers of the original Rust program, checked against the built one.

The scripts are tests/parity/scripts and tests/golden/scripts (every script of
the Rust language, kernel, CLI and MCP tests). tests/golden/answers.jsonl holds
what `sculta eval --json` of the Rust program answered for each, so the check
needs no Rust program. tests/golden/differences.tsv names the scripts where the
Blood answer differs, with the reason; for those the recorded answer is Blood's.

    python tests/golden.py                         check out/sculta
    python tests/golden.py --filter err_           some scripts only
    python tests/golden.py --record PATH_TO_RUST   write answers.jsonl again
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CORPORA = [ROOT / "tests" / "parity" / "scripts", ROOT / "tests" / "golden" / "scripts"]
ANSWERS = ROOT / "tests" / "golden" / "answers.jsonl"
DIFFERENCES = ROOT / "tests" / "golden" / "differences.tsv"
TOLERANCE = 1e-6
TIMING = re.compile(r"\[\d+(\.\d+)?(ms|s|us)\]")
# The two programs triangulate flat regions differently, so counts of vertices,
# faces and edges are not compared. Neither is the order of report lines.
COUNTS = ("verts", "faces", "edges", "tris", "triangles", "tags", "tag_counts")
# Each system words a missing file its own way.
MISSING = re.compile(
    r"(?:The system cannot find the (?:file|path) specified\.|No such file or directory) \(os error [23]\)"
)
TEXT_COUNTS = re.compile(r"\b[VF]=\d+ |(?<=\w)\(\d+\)")


def clean_text(text: str) -> str:
    text = TEXT_COUNTS.sub("", TIMING.sub("", text)).replace("-0.00", "0.00")
    return "\n".join(sorted(text.splitlines()))


def comparable(value: object, key: str = "") -> object:
    if isinstance(value, dict):
        return {k: comparable(v, k) for k, v in value.items() if k not in COUNTS}
    if isinstance(value, list):
        return [comparable(v, key) for v in value]
    if isinstance(value, str):
        value = MISSING.sub("(no such file)", value)
        return clean_text(value) if key in ("text", "out") else value
    return value


def scripts() -> dict[str, pathlib.Path]:
    return {p.stem: p for corpus in CORPORA for p in sorted(corpus.glob("*.sculta"))}


def answer(program: str, path: pathlib.Path) -> dict:
    """One run, without what changes from run to run."""
    first = path.read_text(encoding="utf-8").split("\n", 1)[0].strip()
    if first.startswith("#cmd "):
        args = first[5:].split()
    else:
        flags = first[3:].split() if first.startswith("#! ") else []
        args = ["eval", "--json", *flags, path.name]
    try:
        done = subprocess.run(
            [program, *args], cwd=path.parent, capture_output=True, timeout=120, encoding="utf-8", errors="replace"
        )
    except subprocess.TimeoutExpired:
        return {"status": "timeout"}
    out: dict = {"status": done.returncode}
    try:
        body = json.loads(done.stdout)
    except json.JSONDecodeError:
        body = None
    if isinstance(body, dict):
        for key in ("elapsed_ms", "diff"):
            body.pop(key, None)
        if "text" in body:
            body["text"] = TIMING.sub("", body["text"])
        out["json"] = body
    else:
        out["out"] = TIMING.sub("", done.stdout)
        out["err"] = done.stderr.strip()
    return out


def same(a: object, b: object) -> bool:
    """Equal, with a relative tolerance on numbers."""
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=TOLERANCE, abs_tol=TOLERANCE)
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


def first_gap(a: object, b: object, where: str = "") -> str:
    """The first place where two answers differ, in a few words."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(a.keys() | b.keys()):
            if k not in a or k not in b:
                return f"{where}.{k}: only {'expected' if k in a else 'got'}"
            if not same(a[k], b[k]):
                return first_gap(a[k], b[k], f"{where}.{k}")
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            if not same(x, y):
                return first_gap(x, y, f"{where}[{i}]")
    if isinstance(a, str) and isinstance(b, str):
        for x, y in zip(a.splitlines(), b.splitlines()):
            if x != y:
                at = max(0, next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y))) - 20)
                return f"{where}: {x[at:at + 70]!r} -> {y[at:at + 70]!r}"
    return f"{where}: {str(a)[:70]} -> {str(b)[:70]}"


def run_all(program: str, names: list[str], paths: dict[str, pathlib.Path]) -> dict[str, dict]:
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        return dict(zip(names, pool.map(lambda n: answer(program, paths[n]), names)))


def read_answers() -> dict[str, dict]:
    with ANSWERS.open(encoding="utf-8") as f:
        return {row["name"]: row["answer"] for row in map(json.loads, f)}


def write_answers(answers: dict[str, dict]) -> None:
    with ANSWERS.open("w", encoding="utf-8", newline="\n") as f:
        for name in sorted(answers):
            f.write(json.dumps({"name": name, "answer": answers[name]}, sort_keys=True, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--bin", default=str(ROOT / "out" / "sculta"), help="the built program")
    parser.add_argument("--filter", default="", help="part of a script name")
    parser.add_argument("--record", metavar="RUST", help="record the answers of this Rust program")
    parser.add_argument("--accept", action="store_true", help="store --bin's answers for the listed differences")
    args = parser.parse_args()

    paths = scripts()
    names = [n for n in paths if args.filter in n]
    program = str(pathlib.Path(args.record or args.bin).resolve())
    if not pathlib.Path(program).is_file() and pathlib.Path(program + ".exe").is_file():
        program += ".exe"

    if args.record:
        write_answers(run_all(program, names, paths))
        print(f"recorded {len(names)} answers")
        return 0

    expected = read_answers()
    listed = {}
    if DIFFERENCES.is_file():
        rows = DIFFERENCES.read_text(encoding="utf-8").splitlines()
        listed = dict(row.split("\t", 1) for row in rows if row and not row.startswith("#"))
    if args.accept:
        expected.update(run_all(program, [n for n in names if n in listed], paths))
        write_answers(expected)
        print(f"accepted {len([n for n in names if n in listed])} listed differences")
        return 0

    got = run_all(program, names, paths)
    wrong = [n for n in names if n not in expected or not same(comparable(expected[n]), comparable(got[n]))]
    notes = []
    for name in wrong:
        gap = first_gap(comparable(expected[name]), comparable(got[name])) if name in expected else "no recorded answer"
        notes.append(f"{name} {gap}")
        print(f"DIFFERS {notes[-1]}")
    if wrong and os.environ.get("GITHUB_ACTIONS"):
        text = f"{len(wrong)} of {len(names)} differ\n" + "\n".join(notes[:40])
        print("::error title=Golden answers::" + text.replace("%", "%25").replace("\r", "").replace("\n", "%0A"))
    print(f"{len(names)} scripts, {len(wrong)} differ, {len([n for n in names if n in listed])} listed differences")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
