# Song 43: PEEKABOO HIDE AND SEEK garden maze (origin x=7600). Sunny sky box with fluffy clouds, a GREEN HEDGE MAZE behind the kids
# (tall hedge walls with openings and an arch), round TOPIARY balls on stems, a big OAK TREE (left) to hide behind, colourful FLOWER
# BEDS (tulips + daisies), a red SNEAKER peeking from a bush (front left), a BUNNY behind the flowers and a PUPPY hiding in a bush
# (both pop up), a wooden COUNT SIGN with numbers 1-10 that pop on in turn, butterflies, and a stone path.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col

def _grp(name, c, loc, parent=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    if parent: g.parent = parent
    return g
def _p(o, parent): o.parent = parent; return o
def _txt(name, body, loc, size, mat, c, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.02
    t = bpy.data.objects.new(name, cu); c.objects.link(t); t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t
def _cone(name, r1, r2, d, loc, mat, c, rot=(0, 0, 0), v=12):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=d, location=loc)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = rot; return o
def _eyes(name, g, z, y, r, sep, c, eye, wht, x0=0.0):
    for sx in (-1, 1):
        _p(sph(name + f"_ew{sx}", r, (x0 + sx * sep, y, z), wht, c, seg=10), g)
        _p(sph(name + f"_ep{sx}", r * 0.55, (x0 + sx * sep, y - r * 0.7, z), eye, c, seg=8), g)

def build_hedgemaze(O=Vector((7600, 0, 0))):
    sn = "hedgemaze"; c = col(sn); rnd = random.Random(43)
    W, H = 10.0, 4.4
    sky = M("hm_sky", (0.55, 0.8, 1.0), 0.9, emit=(0.55, 0.8, 1.0), emit_str=0.8)
    box(sn + "_ground", (W + 2, 15, 0.1), (O.x, O.y - 1.5, -0.05), M("hm_grass", (0.32, 0.68, 0.24), 0.9, bump=0.5), c, 0)
    box(sn + "_sky", (W + 2, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5), sky, c, 0)
    for nm, x in (("_left", -W / 2 - 0.5), ("_right", W / 2 + 0.5)):
        box(sn + nm, (0.1, 15, H + 5), (O.x + x, O.y - 1.5, H / 2 + 1.5), sky, c, 0)
    box(sn + "_front", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5), sky, c, 0)
    box(sn + "_top", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 1.4), sky, c, 0)
    cloud = M("hm_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=0.5)
    for k, (x, z) in enumerate([(-3.4, 3.9), (-0.6, 4.3), (2.2, 3.8)]):
        for j in range(3):
            sph(sn + f"_cl{k}{j}", 0.3 + 0.08 * (j == 1), (O.x + x + (j - 1) * 0.35, O.y + 5.1, z + 0.08 * (j == 1)), cloud, c, scale=(1, 0.3, 0.8), seg=12)
    sun = M("hm_sun", (1.0, 0.85, 0.2), 0.3, emit=(1.0, 0.85, 0.2), emit_str=3.0)
    sph(sn + "_sun", 0.5, (O.x + 3.8, O.y + 5.2, 3.9), sun, c, scale=(1, 0.2, 1), seg=20)
    # stone path to the maze arch
    stone = M("hm_stone", (0.78, 0.74, 0.68), 0.8, bump=0.4)
    for k in range(7):
        cyl(sn + f"_path{k}", 0.32, 0.03, (O.x + (0.15 if k % 2 else -0.15), O.y - 1.6 + k * 0.6, 0.015), stone, c, 16)
    # ---- hedge maze walls (back) ----
    hedge = M("hm_hedge", (0.13, 0.42, 0.14), 0.95, bump=1.0, bump_scale=30); hedge2 = M("hm_hedge2", (0.17, 0.5, 0.17), 0.95, bump=1.0, bump_scale=30)
    HY = O.y + 2.6
    for k, (x, w) in enumerate([(-3.3, 2.6), (3.3, 2.6)]):
        box(sn + f"_hw{k}", (w, 0.7, 1.9), (O.x + x, HY, 0.95), hedge, c, 0.12)
    for k, (x, w) in enumerate([(-1.6, 0.8), (1.6, 0.8)]):
        box(sn + f"_hp{k}", (w, 0.7, 2.2), (O.x + x, HY, 1.1), hedge2, c, 0.12)
    # arch over the gap
    bpy.ops.mesh.primitive_torus_add(major_radius=1.25, minor_radius=0.3, location=(O.x, HY, 2.0), major_segments=32, minor_segments=10)
    o = bpy.context.active_object; o.name = sn + "_arch"
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(hedge2); o.rotation_euler = (math.radians(90), 0, 0)
    # inner maze rows behind (depth)
    for k, (x, y, w) in enumerate([(-2.0, 3.8, 3.0), (2.4, 3.8, 3.4), (0.0, 4.6, 5.0), (-4.2, 4.6, 1.6)]):
        box(sn + f"_hin{k}", (w, 0.6, 1.7), (O.x + x, O.y + y, 0.85), hedge if k % 2 else hedge2, c, 0.1)
    for k, x in enumerate([-0.8, 1.2]):
        box(sn + f"_hcr{k}", (0.6, 1.0, 1.7), (O.x + x, O.y + 4.2, 0.85), hedge, c, 0.1)
    # side hedges framing
    for side in (-1, 1):
        box(sn + f"_hs{side}", (0.7, 4.0, 1.6), (O.x + side * 4.7, O.y + 0.4, 0.8), hedge, c, 0.12)
    # topiary balls on stems
    trunk = M("hm_trunk", (0.42, 0.27, 0.15), 0.8, bump=0.6)
    for k, (x, y) in enumerate([(-2.3, 1.7), (2.3, 1.7), (-0.9, 2.0), (0.9, 2.0)]):
        cyl(sn + f"_tps{k}", 0.05, 0.9, (O.x + x, O.y + y, 0.45), trunk, c, 8)
        sph(sn + f"_tpb{k}", 0.38 if k < 2 else 0.3, (O.x + x, O.y + y, 1.05 if k < 2 else 1.0), hedge2, c, seg=18)
        cyl(sn + f"_tpp{k}", 0.22, 0.3, (O.x + x, O.y + y, 0.15), M("hm_pot", (0.75, 0.35, 0.2), 0.7), c, 16)
    # big oak tree (left)
    TX, TY = O.x - 3.7, O.y + 0.6
    cyl(sn + "_oak", 0.32, 2.4, (TX, TY, 1.2), trunk, c, 16)
    leaf = M("hm_leaf", (0.2, 0.55, 0.18), 0.9, bump=0.8)
    for k, (dx, dz, r) in enumerate([(0, 2.9, 1.0), (-0.6, 2.5, 0.7), (0.6, 2.5, 0.75), (0, 3.4, 0.7), (0.3, 2.2, 0.55)]):
        sph(sn + f"_oakl{k}", r, (TX + dx, TY, dz), leaf, c, seg=16)
    # flower beds (right front + left front)
    fl_cols = [(1.0, 0.25, 0.35), (1.0, 0.85, 0.15), (0.65, 0.35, 0.95), (1.0, 0.55, 0.15), (1.0, 0.6, 0.8)]
    flm = [M(f"hm_fl{i}", cc, 0.5) for i, cc in enumerate(fl_cols)]
    stem = M("hm_stem", (0.2, 0.6, 0.2), 0.7)
    bed = M("hm_soil", (0.35, 0.22, 0.12), 0.95, bump=0.6)
    FBX, FBY = O.x + 2.8, O.y + 0.5
    box(sn + "_bed", (2.0, 0.9, 0.12), (FBX, FBY, 0.06), bed, c, 0.05)
    flowers = []
    for k in range(14):
        x = FBX - 0.85 + (k % 7) * 0.28; y = FBY - 0.25 + (k // 7) * 0.45; h = rnd.uniform(0.35, 0.55)
        cyl(sn + f"_fs{k}", 0.015, h, (x, y, h / 2 + 0.1), stem, c, 6)
        f = sph(sn + f"_fh{k}", 0.09, (x, y, h + 0.12), flm[k % 5], c, scale=(1, 1, 1.25), seg=10); flowers.append(f)
    for k in range(8):
        x = O.x - 2.4 + k * 0.22
        cyl(sn + f"_dfs{k}", 0.012, 0.25, (x, O.y + 1.2, 0.12), stem, c, 6)
        sph(sn + f"_dfh{k}", 0.07, (x, O.y + 1.2, 0.28), flm[(k + 2) % 5], c, scale=(1, 0.5, 1), seg=10)
    # bunny behind the flowers (pops up)
    fur = M("hm_bunny", (0.97, 0.95, 0.93), 0.8); pink = M("hm_pink", (1.0, 0.65, 0.72), 0.5)
    eye = M("hm_eye", (0.03, 0.03, 0.03), 0.3); ew = M("hm_ew", (1, 1, 1), 0.3)
    bun = _grp(sn + "_bunny", c, (FBX + 0.2, FBY + 0.45, -0.35))
    _p(sph(sn + "_bunb", 0.2, (0, 0, 0.25), fur, c, scale=(1, 0.9, 1.1), seg=14), bun)
    _p(sph(sn + "_bunh", 0.15, (0, -0.05, 0.55), fur, c, seg=14), bun)
    for sx in (-1, 1):
        _p(sph(sn + f"_bune{sx}", 0.05, (sx * 0.07, -0.02, 0.8), fur, c, scale=(0.7, 0.4, 2.4), seg=10), bun)
        _p(sph(sn + f"_buni{sx}", 0.03, (sx * 0.07, -0.05, 0.8), pink, c, scale=(0.6, 0.3, 2.2), seg=8), bun)
    _eyes(sn + "_bunye", bun, 0.58, -0.17, 0.035, 0.06, c, eye, ew)
    _p(sph(sn + "_bunn", 0.025, (0, -0.2, 0.52), pink, c, seg=8), bun)
    # puppy in the bush (right side, pops out)
    BX, BY = O.x + 4.0, O.y - 0.9
    bush = sph(sn + "_bush", 0.6, (BX, BY, 0.45), hedge2, c, scale=(1.1, 0.9, 0.85), seg=18)
    pup = _grp(sn + "_puppy", c, (BX - 0.1, BY - 0.15, 0.1))
    pf = M("hm_pup", (0.85, 0.6, 0.3), 0.8); dark = M("hm_pupd", (0.35, 0.2, 0.1), 0.8)
    _p(sph(sn + "_puph", 0.2, (0, 0, 0.55), pf, c, seg=14), pup)
    _p(sph(sn + "_pupm", 0.1, (0, -0.15, 0.5), M("hm_muz", (0.98, 0.9, 0.8), 0.8), c, scale=(1.2, 1, 0.8), seg=10), pup)
    _p(sph(sn + "_pupn", 0.04, (0, -0.25, 0.53), eye, c, seg=8), pup)
    for sx in (-1, 1):
        _p(sph(sn + f"_pupe{sx}", 0.08, (sx * 0.19, 0.02, 0.55), dark, c, scale=(0.5, 0.6, 1.4), seg=10), pup)
    _eyes(sn + "_pupy", pup, 0.62, -0.16, 0.035, 0.08, c, eye, ew)
    # sneaker peeking from a bush (front left)
    SX, SY = O.x - 4.0, O.y - 1.0
    sph(sn + "_bush2", 0.55, (SX, SY, 0.4), hedge, c, scale=(1.1, 0.9, 0.85), seg=18)
    shoe = _grp(sn + "_shoe", c, (SX + 0.35, SY - 0.2, 0.0))
    red = M("hm_shoe", (0.9, 0.15, 0.15), 0.5, coat=0.4); sole = M("hm_sole", (0.98, 0.98, 0.98), 0.5)
    _p(box(sn + "_shoeb", (0.36, 0.16, 0.13), (0.02, 0, 0.1), red, c, 0.05), shoe)
    _p(box(sn + "_shoes", (0.4, 0.17, 0.04), (0.02, 0, 0.02), sole, c, 0.02), shoe)
    _p(box(sn + "_shoel", (0.12, 0.17, 0.02), (-0.03, 0, 0.17), sole, c, 0.005), shoe)
    shoe.location.x -= 0.25
    # count sign (wooden board on a post) with numbers 1..10
    wood = sets2.M_wood("hm_wood", (0.78, 0.55, 0.32), (0.6, 0.4, 0.22))
    CX, CY = O.x - 2.6, O.y + 1.9
    cyl(sn + "_cpost", 0.06, 1.6, (CX, CY, 0.8), wood, c, 8)
    box(sn + "_cboard", (1.5, 0.08, 0.9), (CX, CY - 0.05, 1.75), wood, c, 0.03)
    numm = M("hm_num", (1.0, 0.95, 0.4), 0.4, emit=(1.0, 0.85, 0.2), emit_str=1.5)
    nums = []
    for k in range(10):
        t = _txt(sn + f"_n{k + 1}", str(k + 1), (CX, CY - 0.11, 1.75), 0.55, numm, c); t.scale = (0.001, 0.001, 0.001); nums.append(t)
    _txt(sn + "_ctitle", "COUNT!", (CX, CY - 0.11, 2.3), 0.18, M("hm_ttl", (0.95, 0.3, 0.2), 0.5), c)
    # butterflies
    bfly = []
    for k, cc in enumerate([(1.0, 0.5, 0.1), (0.4, 0.6, 1.0), (1.0, 0.4, 0.8)]):
        g = _grp(sn + f"_bf{k}", c, (O.x - 1.5 + k * 1.6, O.y + 1.4, 1.8 + 0.2 * k))
        wm = M(f"hm_bfw{k}", cc, 0.4, emit=cc, emit_str=0.3)
        for sx in (-1, 1):
            w = _p(sph(sn + f"_bfw{k}{sx}", 0.08, (sx * 0.07, 0, 0), wm, c, scale=(1, 0.15, 0.8), seg=8), g); w.rotation_euler = (0, math.radians(sx * 20), 0)
        _p(cyl(sn + f"_bfb{k}", 0.012, 0.12, (0, 0, 0), eye, c, 6, rot=(math.radians(90), 0, 0)), g)
        bfly.append(g)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.97, 0.88))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (0.92, 0.96, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 260, 6.0, c, (1.0, 0.97, 0.9))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.0, 0.6), 160, 7.0, c, (1.0, 0.97, 0.88))
    SETS[sn] = dict(origin=O, coll=c, bunny=bun, puppy=pup, bush=bush, shoe=shoe, nums=nums, numm=numm, butterflies=bfly, flowers=flowers,
                    topiary=[bpy.data.objects[sn + f"_tpb{k}"] for k in range(4)], sun=sun, oak=(TX, TY),
                    cams={"maze_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.35), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.4), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:sign": ((CX + 0.6, O.y - 0.4, 1.9), (CX, CY, 1.75), 28),
                          "insert:flowers": ((FBX - 0.7, O.y - 0.6, 1.4), (FBX + 0.1, FBY + 0.3, 0.55), 28),
                          "insert:bush": ((BX - 1.2, O.y - 0.5, 1.3), (BX - 0.1, BY, 0.6), 30),
                          "insert:shoe": ((SX + 1.2, O.y - 0.5, 1.2), (SX + 0.1, SY - 0.1, 0.25), 30),
                          "insert:arch": ((O.x, O.y - 0.2, 2.3), (O.x, HY + 1.0, 1.3), 24)})
    return SETS[sn]

sets2.build_hedgemaze = build_hedgemaze
