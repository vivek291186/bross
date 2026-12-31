# Song 50: S-N-O-W! SPELL IT WITH OUR BODIES (origin x=10400). A bright snowy PARK on a sunny winter day: snow ground with drifts, four
# giant glowing LETTER BLOCKS S, N, O, W standing behind the kids (each lights up and hops when its letter is sung), snowy pine trees, an
# IGLOO (left), a red SLED and a frozen POND (right), a little bench, falling snowflakes, and a pale blue sky with a winter sun.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def build_snowpark(O=Vector((10400, 0, 0))):
    sn = "snowpark"; c = col(sn); rnd = random.Random(50)
    W, H = 10.0, 5.0
    sky = M("sp_sky", (0.6, 0.8, 1.0), 0.9, emit=(0.62, 0.82, 1.0), emit_str=1.0)
    for nm, sz, loc in (("_sky", (W + 2, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5)), ("_skyl", (0.1, 15, H + 5), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 1.5)),
                        ("_skyr", (0.1, 15, H + 5), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 1.5)), ("_skyf", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    sph(sn + "_sun", 0.5, (O.x + 3.8, O.y + 5.25, 5.6), M("sp_sun", (1, 0.95, 0.7), 0.3, emit=(1, 0.95, 0.7), emit_str=4.0), c, scale=(1, 0.2, 1), seg=20)
    snow = M("sp_snow", (0.96, 0.97, 1.0), 0.75, bump=0.6, bump_scale=25, emit=(0.6, 0.65, 0.75), emit_str=0.12)
    box(sn + "_floor", (W + 2, 10.5, 0.2), (O.x, O.y + 0.2, -0.1), snow, c, 0)
    for k, (x, y, r) in enumerate([(-4.6, 4.0, 1.4), (4.6, 4.0, 1.4), (-1.8, 5.0, 1.2), (1.8, 5.0, 1.3), (-4.9, -2.4, 0.9), (4.9, -2.2, 0.9)]):
        sph(sn + f"_drift{k}", r, (O.x + x, O.y + y, -r * 0.5), snow, c, scale=(1.5, 1, 0.8), seg=20)
    # pine trees
    needle = M("sp_needle", (0.12, 0.45, 0.25), 0.8)
    for k, (x, y, s) in enumerate([(-4.4, 3.4, 1.0), (-3.6, 4.4, 1.2), (4.3, 3.5, 1.1), (3.5, 4.5, 0.9), (0.0, 4.9, 1.3), (-2.2, 4.6, 0.8), (2.4, 4.7, 0.85)]):
        cyl(sn + f"_ptr{k}", 0.08 * s, 0.4 * s, (O.x + x, O.y + y, 0.2 * s), M("sp_trunk", (0.4, 0.26, 0.15), 0.9), c, 10)
        for j, (r, z) in enumerate([(0.6, 0.6), (0.45, 1.05), (0.3, 1.45)]):
            _cone(sn + f"_pt{k}{j}", r * s, 0.02, 0.6 * s, (O.x + x, O.y + y, z * s), needle, c, v=16)
            _cone(sn + f"_ps{k}{j}", r * s * 0.7, 0.02, 0.25 * s, (O.x + x, O.y + y, z * s + 0.2 * s), snow, c, v=16)
    # letter blocks S N O W
    lcol = [(0.95, 0.3, 0.35), (0.3, 0.6, 1.0), (1.0, 0.8, 0.2), (0.4, 0.8, 0.4)]
    letters = []; lmats = []
    for k, ch in enumerate("SNOW"):
        x = -2.4 + k * 1.6
        g = _grp(sn + f"_let{k}", c, (O.x + x, O.y + 2.6, 0))
        lm = M(f"sp_let{k}", lcol[k], 0.4, coat=0.5, emit=lcol[k], emit_str=0.3)
        _p(box(sn + f"_lb{k}", (1.2, 0.5, 1.2), (0, 0, 0.6), M("sp_block", (0.98, 0.98, 1.0), 0.4, coat=0.3), c, 0.06), g)
        t = sets2.text(sn + f"_lt{k}", ch, (0, -0.27, 0.6), 0.95, lm, c, extrude=0.06); t.parent = g
        _p(box(sn + f"_lcap{k}", (1.25, 0.55, 0.12), (0, 0, 1.25), snow, c, 0.05), g)
        letters.append(g); lmats.append(lm)
    # igloo (left)
    IX, IY = O.x - 3.6, O.y + 1.4
    ice = M("sp_ice", (0.85, 0.93, 1.0), 0.3, emit=(0.4, 0.5, 0.6), emit_str=0.15)
    sph(sn + "_igloo", 0.9, (IX, IY, 0), ice, c, scale=(1, 1, 0.85), seg=28)
    cyl(sn + "_igdoor", 0.35, 0.6, (IX + 0.2, IY - 0.75, 0.3), ice, c, 20, rot=(math.radians(90), 0, math.radians(15)))
    cyl(sn + "_igdark", 0.27, 0.62, (IX + 0.2, IY - 0.77, 0.3), M("sp_dark", (0.15, 0.2, 0.3), 0.8), c, 20, rot=(math.radians(90), 0, math.radians(15)))
    # sled + frozen pond (right)
    SX, SY = O.x + 3.4, O.y + 1.2
    sled = _grp(sn + "_sled", c, (SX, SY, 0))
    _p(box(sn + "_sledb", (0.9, 0.4, 0.06), (0, 0, 0.18), M("sp_sled", (0.9, 0.15, 0.15), 0.4, coat=0.6), c, 0.02), sled)
    for sy in (-1, 1): _p(box(sn + f"_sledr{sy}", (1.0, 0.04, 0.04), (0.05, sy * 0.17, 0.05), M("sp_runner", (0.8, 0.8, 0.85), 0.3, metal=0.8), c, 0.01), sled)
    cyl(sn + "_pond", 1.0, 0.02, (O.x + 3.0, O.y - 1.6, 0.01), M("sp_pond", (0.6, 0.85, 1.0), 0.05, coat=1.0, emit=(0.3, 0.5, 0.7), emit_str=0.3), c, 40)
    box(sn + "_bench", (1.2, 0.35, 0.06), (O.x - 3.2, O.y - 1.4, 0.45), M("sp_bench", (0.55, 0.35, 0.2), 0.6), c, 0.02)
    for dx in (-0.5, 0.5): box(sn + f"_bl{dx}", (0.06, 0.3, 0.45), (O.x - 3.2 + dx, O.y - 1.4, 0.22), M("sp_iron", (0.1, 0.1, 0.12), 0.4, metal=0.7), c, 0.01)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.4), (O.x, O.y - 0.4, 1.0), 400, 4.0, c, (1.0, 0.97, 0.92))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 260, 6.0, c, (0.97, 0.98, 1.0))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.6, 0.8), 170, 7.0, c, (1.0, 0.97, 0.92))
    SETS[sn] = dict(origin=O, coll=c, letters=letters, lmats=lmats, sled=sled,
                    cams={"park_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:letters": ((O.x, O.y - 0.2, 1.4), (O.x, O.y + 2.6, 0.75), 34),
                          "insert:igloo": ((IX + 1.6, O.y - 1.2, 1.1), (IX, IY, 0.6), 30)})
    return SETS[sn]

sets2.build_snowpark = build_snowpark
