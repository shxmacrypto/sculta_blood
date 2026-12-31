"""Stands in for clang (`BLOOD_CC`) in a size build. scripts/build_small.py sets it up.

Every call goes to the real clang, with three changes:

* Before a shard is compiled, its trap sites are trimmed. A site keeps the function name and the line
  number, but no longer carries a "file.blood:line" text: `integer_overflow in sculta.mesh.f (line 42)`.
  Those texts are 8 % of the program.
* Functions in FAST are compiled for speed instead of size. Without this, booleans take 13 % more CPU
  cycles than in a plain `--release` build and smooth blends 47 %; with it they are level.
* In the final link on Windows, WS2_32.dll and bcrypt.dll load at their first use, not at every start.
"""
import os, re, subprocess, sys

CLANG = os.environ["SMALL_CC_CLANG"]
SITE = re.compile(r"^(@\.lsite_\w+ = .*?constant )\{ i32, i32, i32 \} \{ (i32 .*?), i32 -2, i32 [^@]*ptr (@\.loc_\w+) .*\}(, align \d+.*)$")
LOC = re.compile(r'^(@\.loc_\w+) = .*? c"[^"]*:(\d+)\\00"')

NAME = re.compile(r'^(@\.fn_\w+ = .*?constant )\[(\d+) x i8\] c"(\w+:)')

# The inner loops, by the start of their names in the IR. A name that no longer exists is only slower.
FAST = re.compile(
    r"blood\$(?:sculta_)?(?:"
    r"sculta\.(?:boolean|bvh4|cdt|box_grid|fasthash|sdf_blend|math)\."
    r"|sculta\.render\.(?:Fb|Pbr|Rig|Shader|Draws|setup|covers|attr|over|blur|encode_png|corner_normals)\b"
    r"|sculta\.uv\.(?:NormalMatrix|conformal|solve_cg|mul_into|solve_chart|relax_arap|segment_charts|pack_maxrects"
    r"|convex_hull|swap_search|best_cut_angle|chart_distortion|halve_by_distance|face_distances)\b"
    r"|sculta\.remesh\.(?:axis_grid|buckets|scan_triangle|connected_q3|manifold_masks|cell_mask|repair_pinches|snap|quad"
    r"|dual_quads|taubin|match_volume|fill_inside|voxel_once)\b|sculta\.deform\.closest_on_tri\b"
    r"|sculta\.step_brep\.(?:write_facets|write_edges|push_fixed|pair_edges)\b"
    r"|std\.(?:f64|num|map_probe_with|map_place_vacant|map_commit_home|bytes\.Bytes)\b"
    r"|std\.text\.push_|std\.compress\.deflate\.(?:plan|deflate|extend|huffman|fill)"
    r")"
)
DEFINE = re.compile(r'^define [^@]*@"?([^"(]+)')
GROUP = re.compile(r"^attributes #(\d+) = (.*)$")
SMALL = re.compile(r" (?:minsize|optsize)\b")


def speed_up(rows):
    """Gives the FAST functions a copy of their attribute group without `minsize optsize`."""
    groups = {m[1]: m[2] for m in map(GROUP.match, rows) if m and SMALL.search(m[2])}
    for i, row in enumerate(rows):
        m = DEFINE.match(row) if row.startswith("define ") else None
        if m and FAST.match(m[1]):
            head, tail = row.rsplit(")", 1)
            rows[i] = head + ")" + re.sub(r"#(\d+)", lambda g: "#9000" + g[1] if g[1] in groups else g[0], tail)
    rows += [f"attributes #9000{k} = {SMALL.sub('', v)}" for k, v in groups.items()]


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
    speed_up(rows)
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
        if os.environ.get("SCULTA_MAP"):
            args.append("-Wl,/lldmap:" + os.path.abspath(os.environ["SCULTA_MAP"]))
    code = subprocess.run([CLANG] + args).returncode
    if mine:
        os.remove(mine)
    sys.exit(code)


main()
