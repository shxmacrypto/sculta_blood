"""The release build: the smallest program that keeps every feature and check. See docs/size.md.

usage: python scripts/build_small.py [ENTRY] [OUT]      (sculta.cli.main, out/sculta[.exe])
env:   BLOOD (blood on PATH), BLOOD_CC (clang on PATH), SCULTA_MAP=FILE (Windows: also writes a link map
       for scripts/blood_size.py)

Runs `blood build --release --opt z --lto full` with scripts/small_cc.py standing in for clang.
"""
import hashlib, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WINDOWS = os.name == "nt"


def main():
    entry = sys.argv[1] if len(sys.argv) > 1 else "sculta.cli.main"
    out = sys.argv[2] if len(sys.argv) > 2 else "out/sculta" + (".exe" if WINDOWS else "")
    out = os.path.abspath(out)
    root = os.path.dirname(HERE)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    clang = shutil.which(os.environ.get("BLOOD_CC") or "clang")
    if not clang:
        sys.exit("build_small: clang 16+ is needed (set BLOOD_CC)")
    script = os.path.join(HERE, "small_cc.py")
    with open(script, "rb") as f:
        rev = hashlib.sha256(f.read()).hexdigest()[:16]
    env = dict(os.environ, SMALL_CC_CLANG=clang, SMALL_CC_PY=script, SMALL_CC_PYTHON=sys.executable)
    with tempfile.TemporaryDirectory(prefix="sculta_small_") as tmp:
        # Blood wants a program with "clang" in its name, and keys its object cache on its bytes.
        fake = os.path.join(tmp, "small-clang" + (".exe" if WINDOWS else ""))
        if WINDOWS:
            subprocess.run([clang, "-O1", "-D_CRT_SECURE_NO_WARNINGS", f'-DREV="{rev}"', "-Wl,/Brepro",
                            os.path.join(HERE, "small_cc_launch.c"), "-o", fake], check=True)
        else:
            with open(fake, "w") as f:
                f.write(f'#!/bin/sh\n# {rev}\nexec "$SMALL_CC_PYTHON" "$SMALL_CC_PY" "$@"\n')
            os.chmod(fake, 0o755)
        env["BLOOD_CC"] = fake
        blood = env.get("BLOOD") or "blood"
        code = subprocess.run([blood, "build", entry, "-o", out, "--release", "--opt", "z", "--lto", "full"], cwd=root, env=env).returncode
    if code:
        sys.exit(code)
    print(f"{out}: {os.path.getsize(out)} bytes")


main()
