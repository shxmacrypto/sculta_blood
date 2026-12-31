"""Size report of a Blood program from an lld map (`/lldmap:FILE`). See docs/size.md.

usage: python scripts/blood_size.py FILE.map [--top N] [--grep TEXT]
"""
import re, sys, collections

HASH = re.compile(r"_?[0-9a-f]{20,64}$")

def rows(path):
    """(address, size, section, name) for every input section, first symbol wins."""
    out, sect = [], ""
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"([0-9a-f]{8}) ([0-9a-f]{8}) +(\d+) (.*)$", line)
        if not m:
            continue
        size, rest = int(m[2], 16), m[4]
        if not rest.startswith(" "):
            sect = rest.strip()
        elif not rest.startswith(" " * 16):
            out.append([int(m[1], 16), size, sect, ""])
        elif out and not out[-1][3]:
            out[-1][3] = rest.strip()
    return out

def split(name):
    """namespace, function without hashes"""
    n = name
    if n.startswith("blood$"):
        n = n[6:].rsplit("$", 1)[0]
        n = HASH.sub("", n).replace("sculta_sculta.", "sculta.")
        p = n.split(".")
        if n.startswith("sculta."):
            return ".".join(p[:2]) if p[1] not in ("dev",) else "sculta.dev", n
        return "std", n
    if n.startswith("__blood_drop"):
        return "(drop glue)", n
    if n.startswith("__blood_clone") or "clone" in n:
        return "(clone glue)", n
    if n.startswith("__blood"):
        return "(runtime)", n
    if n.startswith(".qstr"):
        return "(text constants)", "text"
    return "(other)", re.sub(r"[0-9a-f]{16,}", "#", n) or "(unnamed)"

def main():
    a = sys.argv[1:]
    top = int(a[a.index("--top") + 1]) if "--top" in a else 40
    want = a[a.index("--grep") + 1] if "--grep" in a else ""
    r = rows(a[0])
    for sect in (".text", ".rdata"):
        ns, fn = collections.Counter(), collections.defaultdict(lambda: [0, 0])
        nsn = collections.Counter()
        for _, size, s, name in r:
            if s != sect:
                continue
            k, f = split(name)
            if want and want not in f:
                continue
            ns[k] += size
            nsn[k] += 1
            fn[f][0] += size
            fn[f][1] += 1
        print(f"== {sect} {sum(ns.values())} B, {sum(nsn.values())} pieces")
        for k, v in ns.most_common(top):
            print(f"{v:9} {nsn[k]:5}  {k}")
        print("-- by function (size, copies)")
        for f, (v, n) in sorted(fn.items(), key=lambda x: -x[1][0])[:top]:
            print(f"{v:9} {n:5}  {f}")

main()
