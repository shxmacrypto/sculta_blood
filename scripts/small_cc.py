"""Stands in for clang (`BLOOD_CC`) in a size build. scripts/build_small.py sets it up.

Every call goes to the real clang, with two changes:

* Before a shard is compiled, its trap sites are trimmed. A site keeps the function name and the line
  number, but no longer carries a "file.blood:line" text: `integer_overflow in sculta.mesh.f (line 42)`.
  Those texts are 8 % of the program.
* In the final link on Windows, WS2_32.dll and bcrypt.dll load at their first use, not at every start.
"""
import os, re, subprocess, sys

CLANG = os.environ["SMALL_CC_CLANG"]
SITE = re.compile(r"^(@\.lsite_\w+ = .*?constant )\{ i32, i32, i32 \} \{ (i32 .*?), i32 -2, i32 [^@]*ptr (@\.loc_\w+) .*\}(, align \d+.*)$")
LOC = re.compile(r'^(@\.loc_\w+) = .*? c"[^"]*:(\d+)\\00"')

NAME = re.compile(r'^(@\.fn_\w+ = .*?constant )\[(\d+) x i8\] c"(\w+:)')


def trim(text):
    rows = text.split("\n")
    line = {m[1]: m[2] for m in map(LOC.match, rows) if m}
    for i, row in enumerate(rows):
        m = SITE.match(row) if row.startswith("@.lsite_") else None
        if m and m[3] in line:
            rows[i] = f"{m[1]}{{ i32, i32 }} {{ {m[2]}, i32 {line[m[3]]} }}{m[4]}"
        elif row.startswith("@.fn_"):
            # "sculta:sculta.mesh.f" is "sculta.mesh.f": the package name says nothing new.
            rows[i] = NAME.sub(lambda m: f'{m[1]}[{int(m[2]) - len(m[3])} x i8] c"', row)
        elif "(expr %d)" in row:
            # Same length, so the array type stays right.
            rows[i] = row.replace("(expr %d)", "(line %d)")
    return "\n".join(rows)


def main():
    args, mine = sys.argv[1:], None
    if "-c" in args and args[-1].endswith(".ll"):
        with open(args[-1], encoding="utf-8", newline="") as f:
            text = trim(f.read())
        mine = args[-1] + ".small.ll"
        with open(mine, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        args[-1] = mine
    elif os.name == "nt" and "-flto=full" in args and any(a.startswith("@") for a in args):
        # Not in package.blood: there it turns off the result cache of `blood test`.
        args += ["-Wl,/delayload:WS2_32.dll", "-Wl,/delayload:bcrypt.dll", "-ldelayimp"]
    code = subprocess.run([CLANG] + args).returncode
    if mine:
        os.remove(mine)
    sys.exit(code)


main()
