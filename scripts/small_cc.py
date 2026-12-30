"""Stands in for clang (`BLOOD_CC`) in a size build. scripts/build_small.sh sets it up.

Every call goes to the real clang unchanged, except the last `-flto=full` link:

* A trap site keeps its function name and line number, but no longer carries a "file.blood:line"
  text: `integer_overflow in sculta.mesh.f (line 42)`. Those texts are 8 % of the program.
* WS2_32.dll and bcrypt.dll load at their first use, not at every start (about 2 ms).
"""
import concurrent.futures, os, re, subprocess, sys, tempfile

CLANG = os.environ["SMALL_CC_CLANG"]
SITE = re.compile(
    r"^(@\.lsite_\w+) = (.*?)constant \{ i32, i32, i32 \} \{ "
    r"(i32 trunc \(i64 sub \(i64 ptrtoint \(ptr @[\w.$]+ to i64\), i64 ptrtoint \(ptr @[\w.]+ to i64\)\) to i32\)), "
    r"i32 -2, i32 trunc \(i64 sub \(i64 ptrtoint \(ptr (@\.loc_\w+) .*?align 4"
)
LOC = re.compile(r'^(@\.loc_\w+) = .*? c"[^"]*:(\d+)\\00"')


def trim(text):
    rows = text.split("\n")
    line = {m[1]: m[2] for m in map(LOC.match, rows) if m}
    for i, row in enumerate(rows):
        m = SITE.match(row)
        if m and m[4] in line:
            rows[i] = f"{m[1]} = {m[2]}constant {{ i32, i32 }} {{ {m[3]}, i32 {line[m[4]]} }}, align 4"
        elif "(expr %d)" in row:
            # Same length, so the array type stays right.
            rows[i] = row.replace("(expr %d)", "(line %d)")
    return "\n".join(rows)


def run(args, **kw):
    return subprocess.run([CLANG] + args, **kw)


def objects(rsp):
    lines = open(rsp, encoding="utf-8").read().split("\n")
    return lines, [i for i, l in enumerate(lines) if l.rstrip('"').endswith(".o")]


def link(args, rsp):
    lines, at = objects(rsp)
    paths = [lines[i].strip('"').replace("\\\\", "\\") for i in at]
    keep = "-Wno-override-module"
    target = [a for a in args if a.startswith("--target=")]
    with tempfile.TemporaryDirectory(prefix="small_cc_") as tmp:
        def one(k):
            ll, bc = f"{tmp}/{k}.ll", f"{tmp}/{k}.o"
            with open(paths[k], "rb") as f:
                if f.read(4) != b"BC\xc0\xde":
                    return paths[k]
            quiet = ["-Xclang", "-disable-llvm-passes", keep] + target
            run(["-S", "-emit-llvm", "-x", "ir", paths[k], "-o", ll] + quiet, check=True)
            with open(ll, encoding="utf-8", newline="") as f:
                text = trim(f.read())
            with open(ll, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            run(["-c", "-emit-llvm", ll, "-o", bc] + quiet, check=True)
            return bc
        with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("BLOOD_JOBS", "4"))) as pool:
            new = list(pool.map(one, range(len(paths))))
        for i, p in zip(at, new):
            lines[i] = '"' + p.replace("\\", "/") + '"'
        mine = f"{tmp}/link.rsp"
        with open(mine, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        more = ["-Wl,/delayload:WS2_32.dll", "-Wl,/delayload:bcrypt.dll", "-ldelayimp"]
        return run([a if a != "@" + rsp else "@" + mine for a in args] + more).returncode


def main():
    args = sys.argv[1:]
    rsp = next((a[1:] for a in args if a.startswith("@")), None)
    if rsp and "-flto=full" in args and "-c" not in args and objects(rsp)[1]:
        sys.exit(link(args, rsp))
    sys.exit(run(args).returncode)


main()
