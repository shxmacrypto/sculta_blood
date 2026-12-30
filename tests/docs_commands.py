"""Run every command and script in the documentation with the built programs.

    python tests/docs_commands.py --bin out [--only README.md] [--verbose]

`--bin` holds sculta, sculta-print, sculta-cad, sculta-sheet and sculta-fem.

Fenced blocks: `bash`/`sh` run in a shell, `powershell` in PowerShell (Windows),
`sculta` as a script, `python` with the sandbox wrapper, `json` must parse.
The blocks of one file share a fresh folder, in order. A comment on the line
before a block changes that:

    <!-- doc-test: skip (reason) -->   do not run it
    <!-- doc-test: exit 3 -->          it must exit with this status
    <!-- doc-test: server -->          it talks to a running `sculta serve`
    <!-- doc-test: save NAME -->       write the block to NAME instead
    <!-- doc-test: skip-file (reason) -->  anywhere: ignore the whole file
"""

import argparse
import json
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROGRAMS = ["sculta", "sculta-print", "sculta-cad", "sculta-sheet", "sculta-fem"]
EXE = ".exe" if os.name == "nt" else ""
FENCE = re.compile(r"^(\s*)```([A-Za-z0-9_+-]*)\s*$")
DIRECTIVE = re.compile(r"<!--\s*doc-test:\s*(.*?)\s*-->")
LINK = re.compile(r"\]\(([^)\s]+)\)")


def documents():
    found = [ROOT / n for n in ["README.md", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md", "llms.txt"]]
    found += sorted((ROOT / "docs").rglob("*.md"))
    found += sorted((ROOT / "skills").rglob("*.md"))
    found += sorted((ROOT / "python").rglob("*.md"))
    return found


def blocks(text):
    """Yield (line number, language, directive, body) for every fenced block."""
    lines = text.splitlines()
    directive = None
    i = 0
    while i < len(lines):
        opening = FENCE.match(lines[i])
        if not opening:
            note = DIRECTIVE.search(lines[i])
            if note:
                directive = note.group(1)
            elif lines[i].strip():
                directive = None
            i += 1
            continue
        indent, language = opening.group(1), opening.group(2)
        body = []
        start = i + 1
        i += 1
        while i < len(lines) and lines[i].strip() != "```":
            body.append(lines[i][len(indent):] if lines[i].startswith(indent) else lines[i])
            i += 1
        i += 1
        yield start, language, directive, "\n".join(body) + "\n"
        directive = None


def find_bash():
    if os.name != "nt":
        return shutil.which("bash")
    # `bash` on PATH may be the WSL launcher; use the one that ships with git.
    git = shutil.which("git")
    if git:
        for parent in pathlib.Path(git).resolve().parents:
            candidate = parent / "bin" / "bash.exe"
            if candidate.is_file():
                return str(candidate)
    return shutil.which("bash")


def make_bin(source, target):
    target.mkdir()
    for name in PROGRAMS:
        built = source / (name + EXE)
        if not built.is_file():
            sys.exit(f"missing program: {built}")
        shutil.copy2(built, target / (name + EXE))
    for alias in ["sculta-mcp", "sculta-server"]:
        shutil.copy2(source / ("sculta" + EXE), target / (alias + EXE))
    python = pathlib.Path(sys.executable).as_posix()
    shim = target / "python3"
    shim.write_text(f'#!/bin/sh\nexec "{python}" "$@"\n', newline="\n")
    shim.chmod(0o755)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Server:
    """One `sculta serve`, started when the first block needs it."""

    def __init__(self, binary, env):
        self.binary, self.env = binary, env
        self.process = None
        self.address = None

    def start(self):
        if self.process:
            return self.address
        self.address = f"127.0.0.1:{free_port()}"
        self.process = subprocess.Popen(
            [str(self.binary), "serve", "--bind", self.address, "--workers", "4"],
            env=self.env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                urllib.request.urlopen(f"http://{self.address}/health", timeout=1).read()
                return self.address
            except OSError:
                time.sleep(0.1)
        self.stop()
        raise RuntimeError("`sculta serve` did not answer /health")

    def stop(self):
        if self.process:
            self.process.kill()
            self.process.wait()
            self.process = None


def command_for(language, body, work, tools):
    """The argv and stdin that run a block, or None if the language is not run."""
    if language in ("bash", "sh"):
        script = work / ".block.sh"
        script.write_text(body, encoding="utf-8", newline="\n")
        return [tools["bash"], "-e", "-o", "pipefail", ".block.sh"], None
    if language == "powershell":
        if os.name != "nt":
            return None
        script = work / ".block.ps1"
        script.write_text(body, encoding="utf-8-sig")
        return ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ".block.ps1"], None
    if language == "sculta":
        return [str(tools["sculta"]), "eval", "--strict", "--scene", "-"], body
    if language == "python":
        return [sys.executable, "-"], body
    return None


def check_links(path, text):
    broken = []
    outside_code = re.sub(r"(?ms)^\s*```.*?^\s*```\s*$", "", text)
    for target in LINK.findall(outside_code):
        if "://" in target or target.startswith(("#", "mailto:")):
            continue
        if not (path.parent / target.split("#")[0]).exists():
            broken.append(target)
    return broken


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bin", required=True, type=pathlib.Path)
    parser.add_argument("--only", action="append", help="run only these documents")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    bash = find_bash()
    if not bash:
        sys.exit("bash is needed")
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="sculta-docs-"))
    bin_dir = scratch / "bin"
    make_bin(args.bin.resolve(), bin_dir)

    env = dict(os.environ)
    env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    env["SCULTA_BIN"] = str(bin_dir / ("sculta" + EXE))
    env["PYTHONPATH"] = os.pathsep.join([str(ROOT / "sandbox"), str(ROOT / "python")])
    env["PYTHONIOENCODING"] = "utf-8"
    for name in ["SCULTA_MCP_ROOT", "SCULTA_MCP_LOG", "SCULTA_BIND", "SCULTA_WORKERS"]:
        env.pop(name, None)

    tools = {"bash": bash, "sculta": bin_dir / ("sculta" + EXE)}
    server = Server(tools["sculta"], env)
    ran = skipped = 0
    failures = []
    try:
        for number, path in enumerate(documents()):
            name = path.relative_to(ROOT).as_posix()
            if args.only and name not in args.only:
                continue
            text = path.read_text(encoding="utf-8")
            for target in check_links(path, text):
                failures.append(f"{name}: broken link {target}")
            if "doc-test: skip-file (" in text:
                continue
            work = scratch / f"doc{number}"
            work.mkdir()
            for line, language, directive, body in blocks(text):
                where = f"{name}:{line}"
                directive = directive or ""
                if directive.startswith("skip"):
                    if not re.fullmatch(r"skip \(.+\)", directive):
                        failures.append(f"{where}: skip needs a reason")
                    skipped += 1
                    continue
                if directive.startswith("save "):
                    (work / directive[5:]).write_text(body, encoding="utf-8", newline="\n")
                    continue
                if language == "json":
                    try:
                        json.loads(body)
                        ran += 1
                    except ValueError as error:
                        failures.append(f"{where}: invalid JSON: {error}")
                    continue
                if directive == "server":
                    body = body.replace("127.0.0.1:8080", server.start())
                command = command_for(language, body, work, tools)
                if command is None:
                    continue
                expected = int(directive[5:]) if directive.startswith("exit ") else 0
                argv, stdin = command
                if args.verbose:
                    print(f"run {where}", flush=True)
                try:
                    done = subprocess.run(
                        argv, cwd=work, env=env, input=stdin, capture_output=True,
                        encoding="utf-8", errors="replace", timeout=120)
                except subprocess.TimeoutExpired:
                    failures.append(f"{where}: timed out")
                    continue
                ran += 1
                if done.returncode != expected:
                    output = (done.stdout[-800:] + done.stderr[-800:]).strip()
                    failures.append(f"{where}: exit {done.returncode}, expected {expected}\n{output}")
    finally:
        server.stop()
        shutil.rmtree(scratch, ignore_errors=True)

    for failure in failures:
        print(f"FAIL {failure}")
    print(f"{ran} blocks run, {skipped} skipped, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
