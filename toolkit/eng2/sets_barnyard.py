# Story 53: THE BUS LOST ITS WHEEL! (origin x=11600). A cheerful BARNYARD: a big red BARN with white trim, a hay loft and X doors,
# a silo, round HAY BALES and a tall HAYSTACK (the lost wheel hides behind it), a white picket fence, a water trough, a few chickens'
# feed sacks, and four cute low-poly ANIMALS standing in front of the barn: a black-and-white COW (left), a fluffy SHEEP, a pink PIG
# and a yellow DUCK (right); each has a head group so it can nod. Sunny sky box with clouds and green hills.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def build_barnyard(O=Vector((11600, 0, 0))):
    sn = "barnyard"; c = col(sn); rnd = random.Random(531)
    W, H = 10.0, 5.0
    sky = M("by_sky", (0.5, 0.76, 1.0), 0.9, emit=(0.52, 0.78, 1.0), emit_str=1.05)
    for nm, sz, loc in (("_sky", (W + 8, 0.1, H + 5), (O.x, O.y + 7.4, H / 2 + 1.5)), ("_skyl", (0.1, 17, H + 5), (O.x - W / 2 - 1.5, O.y - 1.0, H / 2 + 1.5)),
                        ("_skyr", (0.1, 17, H + 5), (O.x + W / 2 + 1.5, O.y - 1.0, H / 2 + 1.5)), ("_skyf", (W + 4, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 4, 17, 0.1), (O.x, O.y - 1.0, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    cloud = M("by_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=1.25)
    for k, (x, z) in enumerate([(-5.0, 6.3), (-1.0, 6.8), (5.0, 6.0)]):
        for j in range(4): sph(sn + f"_cl{k}{j}", 0.4 + 0.1 * (j % 2), (O.x + x + (j - 1.5) * 0.44, O.y + 7.2, z + 0.1 * (j % 2)), cloud, c, scale=(1, 0.3, 0.75), seg=12)
    for k, (x, r) in enumerate([(-7.0, 4.0), (6.5, 4.4)]):
        sph(sn + f"_hill{k}", r, (O.x + x, O.y + 7.0, -r * 0.7), M(f"by_hill{k}", (0.32, 0.6, 0.26), 0.9, emit=(0.06, 0.14, 0.05), emit_str=0.3), c, scale=(1.3, 0.35, 1), seg=24)
    # ground: grass with a dirt yard patch
    grass = M("by_grass", (0.4, 0.74, 0.3), 0.9, bump=0.5, bump_scale=30, emit=(0.05, 0.12, 0.04), emit_str=0.25)
    box(sn + "_floor", (W + 6, 13.5, 0.2), (O.x, O.y + 0.4, -0.1), grass, c, 0)
    dirt = M("by_dirt", (0.66, 0.5, 0.32), 0.95, bump=0.6, bump_scale=20)
    cyl(sn + "_yard", 3.6, 0.02, (O.x, O.y + 0.4, 0.011), dirt, c, 48).scale = (1.5, 0.75, 1)
    # the barn (centre back)
    red = M("by_barn", (0.78, 0.12, 0.1), 0.7, bump=0.2); white = M("by_white", (0.98, 0.98, 0.96), 0.5)
    BX, BY = O.x + 0.3, O.y + 4.8
    box(sn + "_barn", (4.4, 2.4, 2.8), (BX, BY, 1.4), red, c, 0.03)
    for sx in (-1, 1):
        r = box(sn + f"_roof{sx}", (2.55, 2.6, 0.14), (BX + sx * 1.05, BY, 3.25), M("by_roof", (0.35, 0.3, 0.3), 0.6), c, 0.02)
        r.rotation_euler = (0, math.radians(-sx * 35), 0)
    # gable front (triangle made of a rotated box clipped by the wall look)
    g = box(sn + "_gable", (2.6, 0.12, 2.6), (BX, BY - 1.15, 2.85), red, c, 0.02); g.rotation_euler = (0, math.radians(45), 0); g.scale = (1, 1, 1)
    box(sn + "_loft", (0.9, 0.06, 0.8), (BX, BY - 1.24, 3.0), white, c, 0.02)
    box(sn + "_loftd", (0.72, 0.07, 0.62), (BX, BY - 1.25, 3.0), M("by_dark", (0.25, 0.12, 0.08), 0.8), c, 0.01)
    for sx in (-1, 1):
        box(sn + f"_door{sx}", (0.95, 0.06, 1.7), (BX + sx * 0.5, BY - 1.23, 0.85), red, c, 0.01)
        box(sn + f"_dtrim{sx}", (0.95, 0.07, 0.08), (BX + sx * 0.5, BY - 1.25, 1.66), white, c, 0.005)
        for d in (-1, 1):
            x_ = box(sn + f"_dx{sx}{d}", (1.25, 0.07, 0.08), (BX + sx * 0.5, BY - 1.26, 0.85), white, c, 0.005)
            x_.rotation_euler = (0, math.radians(d * 58), 0)
    box(sn + "_trim", (4.45, 0.07, 0.1), (BX, BY - 1.22, 2.78), white, c, 0.005)
    # silo (right of barn)
    cyl(sn + "_silo", 0.8, 3.8, (BX + 3.3, BY + 0.4, 1.9), M("by_silo", (0.82, 0.84, 0.86), 0.4, metal=0.4), c, 32)
    sph(sn + "_silot", 0.8, (BX + 3.3, BY + 0.4, 3.8), M("by_silot", (0.55, 0.3, 0.25), 0.5), c, scale=(1, 1, 0.6), seg=24)
    # picket fence across the back, left and right of the barn
    for side, x0, x1 in (("l", -6.5, -2.2), ("r", 2.8, 6.5)):
        n = int((x1 - x0) / 0.4)
        for k in range(n + 1):
            box(sn + f"_pk{side}{k}", (0.1, 0.05, 0.8), (O.x + x0 + k * 0.4, O.y + 3.3, 0.4), white, c, 0.01)
        for z in (0.25, 0.6): box(sn + f"_pr{side}{z}", (x1 - x0 + 0.1, 0.04, 0.08), (O.x + (x0 + x1) / 2, O.y + 3.28, z), white, c, 0.005)
    # hay: round bales + tall haystack (left)
    hay = M("by_hay", (0.92, 0.78, 0.35), 0.95, bump=0.8, bump_scale=40)
    for k, (x, y) in enumerate([(-4.2, 2.2), (-3.4, 2.6), (4.6, 2.0)]):
        cyl(sn + f"_bale{k}", 0.45, 0.8, (O.x + x, O.y + y, 0.45), hay, c, 24, rot=(math.radians(90), 0, 0))
    HX, HY = O.x - 2.6, O.y + 1.6
    hs = _cone(sn + "_haystack", 1.0, 0.25, 1.9, (HX, HY, 0.95), hay, c)
    sph(sn + "_haytop", 0.3, (HX, HY, 1.95), hay, c, seg=12)
    # water trough (right)
    box(sn + "_trough", (1.0, 0.45, 0.4), (O.x + 3.6, O.y + 1.4, 0.2), M("by_trough", (0.5, 0.52, 0.55), 0.4, metal=0.6), c, 0.03)
    box(sn + "_water", (0.9, 0.36, 0.02), (O.x + 3.6, O.y + 1.4, 0.38), M("by_water", (0.4, 0.7, 1.0), 0.05, emit=(0.3, 0.55, 0.9), emit_str=0.4), c, 0)
    # ---------- animals (face the camera, -y) ----------
    animals = {}
    def eye(nm, loc, parent):
        _p(sph(nm, 0.035, loc, M("by_eye", (0.05, 0.05, 0.05), 0.2), c, seg=10), parent)
        _p(sph(nm + "h", 0.012, (loc[0] + 0.012, loc[1] - 0.03, loc[2] + 0.012), M("by_eyeh", (1, 1, 1), 0.2, emit=(1, 1, 1), emit_str=1), c, seg=6), parent)
    # COW (left)
    cx, cy = O.x - 3.4, O.y + 0.6
    cow = _grp(sn + "_cow", c, (cx, cy, 0)); cw = M("by_cow", (0.97, 0.97, 0.95), 0.6); ck = M("by_cowk", (0.1, 0.1, 0.1), 0.6)
    _p(box(sn + "_cowb", (0.6, 1.2, 0.6), (0, 0.3, 0.85), cw, c, 0.15), cow)
    for k, (x, y, s) in enumerate([(0.31, 0.1, 0.22), (-0.31, 0.5, 0.2), (0.31, 0.65, 0.16)]): _p(sph(sn + f"_cows{k}", s, (x * 0.95, y, 0.9), ck, c, scale=(0.2, 1, 1), seg=12), cow)
    for k, (x, y) in enumerate([(-0.2, -0.15), (0.2, -0.15), (-0.2, 0.75), (0.2, 0.75)]): _p(cyl(sn + f"_cowl{k}", 0.07, 0.6, (x, y, 0.3), cw, c, 10), cow)
    ch = _p(_grp(sn + "_cowhead", c, (0, -0.35, 1.05)), cow)
    _p(box(sn + "_cowh", (0.42, 0.42, 0.45), (0, -0.1, 0.05), cw, c, 0.12), ch)
    _p(box(sn + "_cowsn", (0.36, 0.14, 0.2), (0, -0.33, -0.08), M("by_cowsn", (1, 0.7, 0.72), 0.5), c, 0.06), ch)
    for sx in (-1, 1):
        eye(sn + f"_cowe{sx}", (sx * 0.1, -0.32, 0.12), ch)
        _p(_cone(sn + f"_cowhn{sx}", 0.04, 0.01, 0.16, (sx * 0.16, -0.05, 0.33), M("by_horn", (0.95, 0.9, 0.75), 0.5), c), ch)
        _p(box(sn + f"_cowear{sx}", (0.16, 0.05, 0.08), (sx * 0.27, -0.05, 0.18), cw, c, 0.03), ch)
    animals["cow"] = (cow, ch)
    # SHEEP
    sx_, sy_ = O.x + 2.0, O.y + 0.9
    sheep = _grp(sn + "_sheep", c, (sx_, sy_, 0)); wool = M("by_wool", (0.98, 0.97, 0.94), 0.95, bump=0.6, bump_scale=30); face = M("by_sface", (0.15, 0.13, 0.12), 0.6)
    for k in range(7):
        _p(sph(sn + f"_wool{k}", 0.24, (0.15 * math.cos(k) , 0.18 * math.sin(k * 1.3) + 0.1, 0.62 + 0.08 * (k % 3)), wool, c, seg=12), sheep)
    for k, (x, y) in enumerate([(-0.13, -0.05), (0.13, -0.05), (-0.13, 0.3), (0.13, 0.3)]): _p(cyl(sn + f"_shl{k}", 0.04, 0.42, (x, y, 0.21), face, c, 8), sheep)
    sh = _p(_grp(sn + "_sheephead", c, (0, -0.25, 0.78)), sheep)
    _p(sph(sn + "_shh", 0.15, (0, -0.06, 0), face, c, scale=(0.9, 1.1, 1.1), seg=14), sh)
    _p(sph(sn + "_shtop", 0.12, (0, -0.02, 0.13), wool, c, seg=10), sh)
    for sx in (-1, 1): eye(sn + f"_she{sx}", (sx * 0.06, -0.2, 0.03), sh); _p(sph(sn + f"_shear{sx}", 0.06, (sx * 0.17, -0.02, 0.02), face, c, scale=(1.5, 0.5, 0.6), seg=8), sh)
    animals["sheep"] = (sheep, sh)
    # PIG
    px, py = O.x + 3.1, O.y + 0.3
    pig = _grp(sn + "_pig", c, (px, py, 0)); pink = M("by_pig", (1.0, 0.68, 0.72), 0.5)
    _p(sph(sn + "_pigb", 0.32, (0, 0.15, 0.4), pink, c, scale=(0.95, 1.2, 0.9), seg=18), pig)
    for k, (x, y) in enumerate([(-0.14, -0.05), (0.14, -0.05), (-0.14, 0.35), (0.14, 0.35)]): _p(cyl(sn + f"_pigl{k}", 0.05, 0.2, (x, y, 0.1), pink, c, 8), pig)
    pg = _p(_grp(sn + "_pighead", c, (0, -0.22, 0.47)), pig)
    _p(sph(sn + "_pigh", 0.22, (0, -0.02, 0), pink, c, seg=16), pg)
    _p(cyl(sn + "_pigsn", 0.09, 0.08, (0, -0.22, -0.03), M("by_pigsn", (0.95, 0.5, 0.58), 0.5), c, 16, rot=(math.radians(90), 0, 0)), pg)
    for sx in (-1, 1):
        eye(sn + f"_pige{sx}", (sx * 0.08, -0.18, 0.08), pg)
        _p(_cone(sn + f"_pigear{sx}", 0.07, 0.01, 0.12, (sx * 0.13, 0.0, 0.2), pink, c), pg)
    animals["pig"] = (pig, pg)
    # DUCK
    dx, dy = O.x + 4.0, O.y - 0.1
    duck = _grp(sn + "_duck", c, (dx, dy, 0)); dy_ = M("by_duck", (1.0, 0.88, 0.15), 0.5); orange = M("by_beak", (1.0, 0.5, 0.1), 0.5)
    _p(sph(sn + "_duckb", 0.16, (0, 0.05, 0.2), dy_, c, scale=(0.9, 1.25, 0.85), seg=14), duck)
    dg = _p(_grp(sn + "_duckhead", c, (0, -0.1, 0.38)), duck)
    _p(sph(sn + "_duckh", 0.1, (0, 0, 0), dy_, c, seg=12), dg)
    _p(box(sn + "_duckbk", (0.08, 0.1, 0.03), (0, -0.11, -0.01), orange, c, 0.01), dg)
    for sx in (-1, 1): eye(sn + f"_ducke{sx}", (sx * 0.045, -0.08, 0.03), dg)
    animals["duck"] = (duck, dg)
    # feed sacks by the barn
    for k, x in enumerate((-1.6, -1.2)):
        sph(sn + f"_sack{k}", 0.25, (BX + x, BY - 1.6, 0.25), M("by_sack", (0.8, 0.7, 0.5), 0.9), c, scale=(0.8, 0.6, 1.1), seg=12)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.6), (O.x, O.y - 0.4, 1.0), 450, 4.0, c, (1.0, 0.96, 0.88))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 230, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 300, 6.0, c, (1.0, 0.98, 0.92))
    area(sn + "_back", (O.x, O.y - 1.5, 3.0), (O.x, O.y + 3.0, 1.2), 220, 8.0, c, (1.0, 0.95, 0.88))
    SETS[sn] = dict(origin=O, coll=c, animals=animals, hay=(HX, HY), barn=(BX, BY),
                    cams={"farm_wide": ((O.x, O.y - 6.8, 1.7), (O.x, O.y + 1.4, 1.5), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.2, 1.6), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.6), (O.x, O.y + 0.8, 0.5), 20),
                          "insert:cow": ((cx + 0.9, O.y - 1.6, 1.2), (cx, cy - 0.3, 0.95), 28),
                          "insert:sheep": ((sx_ - 0.6, O.y - 1.0, 0.9), (sx_, sy_ - 0.2, 0.7), 30),
                          "insert:pig": ((px - 0.7, O.y - 1.2, 0.7), (px, py - 0.2, 0.45), 30),
                          "insert:duck": ((dx - 0.6, O.y - 1.4, 0.5), (dx, dy - 0.1, 0.3), 32),
                          "insert:hay": ((HX + 1.4, O.y - 1.2, 1.2), (HX, HY, 0.9), 26),
                          "insert:barn": ((O.x + 0.3, O.y - 1.6, 1.4), (BX, BY, 2.2), 22)})
    return SETS[sn]

sets2.build_barnyard = build_barnyard
