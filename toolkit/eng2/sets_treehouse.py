# Song 46: ONE FOR YOU, ONE FOR ME! (origin x=8800). A sunny TREEHOUSE snack deck: wooden plank deck with rails, a big tree trunk
# behind with a leafy canopy and hanging string lights + bunting, a snack TABLE (back right) with a giant COOKIE (two halves that can
# split), a bowl of ORANGES and orange segments, two COCOA mugs with steam, a cookie jar; a PUPPY (left) with a bone bowl; a rope swing,
# flower pots, and a bright blue sky box with puffy clouds.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, M_wood, box, cyl, sph, area, col
from sets_xmas import _grp, _p, _cone, _torus

def build_treehouse(O=Vector((8800, 0, 0))):
    sn = "treehouse"; c = col(sn); rnd = random.Random(46)
    W, H = 10.0, 5.0
    sky = M("th_sky", (0.45, 0.72, 1.0), 0.9, emit=(0.5, 0.75, 1.0), emit_str=1.0)
    for nm, sz, loc in (("_sky", (W + 2, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5)), ("_skyl", (0.1, 15, H + 5), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 1.5)),
                        ("_skyr", (0.1, 15, H + 5), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 1.5)), ("_skyf", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    cloud = M("th_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=1.2)
    clouds = []
    for k, (x, z) in enumerate([(-3.8, 5.6), (-0.5, 6.3), (3.2, 5.8), (5.0, 4.8), (-5.2, 4.6)]):
        g = _grp(sn + f"_cloud{k}", c, (O.x + x, O.y + 5.25, z))
        for j in range(4):
            _p(sph(sn + f"_cl{k}{j}", 0.35 + 0.12 * (j % 2), ((j - 1.5) * 0.4, 0, 0.1 * (j % 2)), cloud, c, scale=(1, 0.3, 0.8), seg=12), g)
        clouds.append(g)
    # far green treetops below the deck (seen past the rails)
    leaf2 = M("th_leaf2", (0.25, 0.6, 0.25), 0.8, emit=(0.08, 0.2, 0.08), emit_str=0.3)
    for k in range(12):
        sph(sn + f"_far{k}", rnd.uniform(0.9, 1.4), (O.x + rnd.uniform(-5.5, 5.5), O.y + 5.0, rnd.uniform(0.2, 1.4)), leaf2, c, scale=(1, 0.4, 0.8), seg=14)
    # deck
    wood = M_wood("th_plank", (0.62, 0.4, 0.22), (0.48, 0.3, 0.16), scale=6.0)
    box(sn + "_floor", (W + 2, 10.5, 0.2), (O.x, O.y + 0.2, -0.1), wood, c, 0)
    railm = M_wood("th_rail", (0.55, 0.34, 0.18), (0.4, 0.24, 0.12), scale=4.0)
    for k in range(13):
        x = -4.8 + k * 0.8; cyl(sn + f"_post{k}", 0.05, 0.9, (O.x + x, O.y + 3.7, 0.45), railm, c, 10)
    box(sn + "_rail", (W, 0.1, 0.1), (O.x, O.y + 3.7, 0.92), railm, c, 0.02)
    # trunk + canopy (behind, left of centre)
    TX, TY = O.x - 1.6, O.y + 4.4
    bark = M("th_bark", (0.4, 0.26, 0.15), 0.9, bump=1.0, bump_scale=30)
    cyl(sn + "_trunk", 0.55, 7.0, (TX, TY, 3.0), bark, c, 24)
    leaf = M("th_leaf", (0.3, 0.68, 0.28), 0.8, bump=0.6, emit=(0.1, 0.25, 0.08), emit_str=0.2)
    leaves = []
    for k, (x, y, z, r) in enumerate([(-2.6, 4.2, 4.6, 1.5), (-0.6, 4.6, 5.0, 1.6), (1.6, 4.4, 4.7, 1.4), (3.6, 4.6, 4.9, 1.3), (-4.4, 4.0, 4.2, 1.2), (0.6, 3.6, 4.3, 1.1)]):
        leaves.append(sph(sn + f"_can{k}", r, (O.x + x, O.y + y, z), leaf, c, scale=(1.2, 0.8, 0.7), seg=18))
    # string lights + bunting across the top
    bulb = [M("th_bulbA", (1, 0.85, 0.4), 0.3, emit=(1, 0.8, 0.35), emit_str=4.0), M("th_bulbB", (1, 0.5, 0.6), 0.3, emit=(1, 0.45, 0.55), emit_str=4.0)]
    for k in range(18):
        x = -4.3 + k * 0.5; z = 3.3 - 0.35 * math.sin(math.pi * (k / 17.0))
        sph(sn + f"_bulb{k}", 0.055, (O.x + x, O.y + 3.3, z), bulb[k % 2], c, seg=8)
    flagc = [(0.95, 0.3, 0.3), (1, 0.8, 0.2), (0.3, 0.7, 1.0), (0.4, 0.8, 0.4), (0.85, 0.45, 0.9)]
    bunting = []
    for k in range(14):
        x = -3.9 + k * 0.6; z = 3.0 - 0.3 * math.sin(math.pi * (k / 13.0))
        f_ = _cone(sn + f"_flag{k}", 0.17, 0.0, 0.02, (O.x + x, O.y + 3.0, z - 0.17), M(f"th_flag{k % 5}", flagc[k % 5], 0.6), c, rot=(math.radians(90), math.radians(180), 0), v=3)
        bunting.append(f_)
    # snack table (back right)
    BX, BY = O.x + 2.6, O.y + 1.6
    tablem = M_wood("th_table", (0.75, 0.5, 0.3), (0.6, 0.38, 0.22), scale=3.0)
    box(sn + "_ttop", (2.0, 0.9, 0.08), (BX, BY, 0.78), tablem, c, 0.02)
    box(sn + "_tcloth", (2.05, 0.95, 0.02), (BX, BY, 0.83), M("th_cloth", (0.95, 0.4, 0.45), 0.7), c, 0.005)
    for dx in (-0.9, 0.9):
        for dy in (-0.38, 0.38): box(sn + f"_tleg{dx}{dy}", (0.07, 0.07, 0.76), (BX + dx, BY + dy, 0.38), tablem, c, 0.01)
    cookm = M("th_cookie", (0.85, 0.6, 0.3), 0.7, bump=0.8, bump_scale=40); chip = M("th_chip", (0.25, 0.13, 0.06), 0.6)
    cookie = []
    for k, sx in enumerate((-1, 1)):
        g = _grp(sn + f"_cookie{k}", c, (BX - 0.55, BY - 0.05, 1.12))
        half = _p(cyl(sn + f"_ck{k}", 0.28, 0.06, (0, 0, 0), cookm, c, 32, rot=(math.radians(90), 0, 0)), g)
        half.scale = (0.5, 1, 1); half.location = (sx * 0.14, 0, 0)
        for j in range(3):
            _p(sph(sn + f"_chip{k}{j}", 0.03, (sx * (0.06 + 0.06 * j), -0.035, 0.1 - 0.09 * j), chip, c, seg=6), g)
        cookie.append(g)
    cyl(sn + "_stand", 0.04, 0.3, (BX - 0.55, BY, 0.98), M("th_stand", (0.9, 0.9, 0.92), 0.3, metal=0.5), c, 10)
    orm = M("th_orange", (1.0, 0.55, 0.1), 0.5, bump=0.4); segm = M("th_seg", (1.0, 0.7, 0.25), 0.5, emit=(0.5, 0.25, 0.05), emit_str=0.2)
    cyl(sn + "_bowl", 0.26, 0.12, (BX + 0.15, BY, 0.9), M("th_bowl", (0.3, 0.6, 0.95), 0.3, coat=0.5), c, 24)
    for k, (dx, dy) in enumerate([(-0.08, 0), (0.1, 0.05), (0.0, -0.1)]):
        sph(sn + f"_or{k}", 0.1, (BX + 0.15 + dx, BY + dy, 1.02), orm, c, seg=14)
    segs = []
    for k in range(4):
        s = sph(sn + f"_seg{k}", 0.06, (BX + 0.15, BY - 0.25, 0.86), segm, c, scale=(1.2, 0.6, 0.5), seg=10); s.scale = (0.001, 0.001, 0.001); segs.append(s)
    mugm = [M("th_mug0", (0.95, 0.95, 0.97), 0.3, coat=0.5), M("th_mug1", (0.9, 0.3, 0.3), 0.3, coat=0.5)]; cocoa = M("th_cocoa", (0.35, 0.18, 0.08), 0.3)
    mugs = []
    for k, dx in enumerate((0.6, 0.85)):
        cyl(sn + f"_mug{k}", 0.08, 0.16, (BX + dx, BY - 0.1, 0.93), mugm[k], c, 20)
        cyl(sn + f"_coc{k}", 0.07, 0.01, (BX + dx, BY - 0.1, 1.005), cocoa, c, 20)
        mugs.append((BX + dx, BY - 0.1, 1.02))
    jar = cyl(sn + "_jar", 0.15, 0.32, (BX + 0.55, BY + 0.25, 0.99), M("th_jar", (0.85, 0.95, 1.0), 0.05, alpha=0.4), c, 24)
    # puppy (left) + bowl
    PX, PY = O.x - 3.2, O.y + 0.9
    pup = _grp(sn + "_puppy", c, (PX, PY, 0))
    fur = M("th_fur", (0.85, 0.65, 0.4), 0.8); fur2 = M("th_fur2", (0.6, 0.4, 0.22), 0.8); nose = M("th_nose", (0.08, 0.06, 0.06), 0.4)
    _p(sph(sn + "_pbody", 0.3, (0, 0, 0.35), fur, c, scale=(0.9, 1.3, 0.9), seg=18), pup)
    _p(sph(sn + "_phead", 0.22, (0, -0.42, 0.62), fur, c, seg=18), pup)
    _p(sph(sn + "_psnout", 0.1, (0, -0.6, 0.57), fur, c, scale=(1, 1.1, 0.8), seg=12), pup)
    _p(sph(sn + "_pnose", 0.035, (0, -0.7, 0.6), nose, c, seg=8), pup)
    for k, sx in enumerate((-1, 1)):
        _p(sph(sn + f"_pear{k}", 0.09, (sx * 0.17, -0.38, 0.72), fur2, c, scale=(0.5, 0.6, 1.3), seg=10), pup)
        _p(sph(sn + f"_peye{k}", 0.03, (sx * 0.08, -0.6, 0.69), nose, c, seg=8), pup)
        for j, dy in enumerate((-0.25, 0.25)):
            _p(cyl(sn + f"_pleg{k}{j}", 0.06, 0.25, (sx * 0.16, dy, 0.12), fur, c, 10), pup)
    tail = _p(_grp(sn + "_ptail", c, (0, 0.38, 0.45)), pup)
    t = _p(cyl(sn + "_ptailm", 0.035, 0.3, (0, 0.1, 0.1), fur2, c, 8), tail); t.rotation_euler = (math.radians(-50), 0, 0)
    cyl(sn + "_pbowl", 0.16, 0.08, (PX + 0.45, PY - 0.5, 0.04), M("th_pbowl", (0.3, 0.75, 0.4), 0.3), c, 20)
    bone = _grp(sn + "_bone", c, (PX + 0.45, PY - 0.5, 1.6))
    bm = M("th_bone", (0.97, 0.95, 0.9), 0.5)
    _p(cyl(sn + "_bonem", 0.03, 0.28, (0, 0, 0), bm, c, 10, rot=(0, math.radians(90), 0)), bone)
    for sx in (-1, 1):
        for sy in (-1, 1): _p(sph(sn + f"_bonek{sx}{sy}", 0.04, (sx * 0.15, sy * 0.03, 0), bm, c, seg=8), bone)
    bone.scale = (0.001, 0.001, 0.001)
    # rope swing + flower pots
    for sx in (-1, 1): cyl(sn + f"_rope{sx}", 0.012, 2.6, (O.x - 4.2 + sx * 0.25, O.y + 2.6, 2.1), M("th_rope", (0.8, 0.7, 0.5), 0.8), c, 6)
    swing = box(sn + "_swing", (0.65, 0.25, 0.05), (O.x - 4.2, O.y + 2.6, 0.8), railm, c, 0.01)
    for k, (x, y, cc) in enumerate([(-4.5, -1.0, (1, 0.4, 0.6)), (4.5, -1.2, (1, 0.85, 0.2)), (4.3, 3.0, (0.6, 0.5, 1.0))]):
        cyl(sn + f"_pot{k}", 0.17, 0.28, (O.x + x, O.y + y, 0.14), M("th_pot", (0.8, 0.4, 0.25), 0.7), c, 16)
        for j in range(5):
            a = j * 1.25; sph(sn + f"_fl{k}{j}", 0.07, (O.x + x + math.cos(a) * 0.1, O.y + y + math.sin(a) * 0.1, 0.42), M(f"th_fl{k}", cc, 0.5), c, seg=8)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.4), (O.x, O.y - 0.4, 1.0), 420, 4.0, c, (1.0, 0.97, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.9, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 280, 6.0, c, (1.0, 0.98, 0.92))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.0, 0.8), 160, 7.0, c, (1.0, 0.95, 0.85))
    SETS[sn] = dict(origin=O, coll=c, clouds=clouds, bunting=bunting, bulbs=bulb, cookie=cookie, segs=segs, mugs=mugs, puppy=pup, tail=tail,
                    bone=bone, swing=swing, leaves=leaves, table=(BX, BY),
                    cams={"deck_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:cookie": ((BX - 1.6, O.y - 0.5, 1.35), (BX - 0.4, BY, 1.0), 28),
                          "insert:puppy": ((PX + 1.3, O.y - 1.1, 1.0), (PX, PY, 0.5), 28),
                          "insert:cocoa": ((BX + 0.2, O.y - 0.2, 1.4), (BX + 0.7, BY, 0.95), 30)})
    return SETS[sn]

sets2.build_treehouse = build_treehouse
