# Song 37: MOO MOO FARM BAND barnyard stage (origin x=5200). Sunny sky backdrop with green hills, a big RED BARN behind the kids whose
# two DOORS swing open, a hay-bale stage, a white picket fence, and an ANIMAL BAND on hay bales: COW with a bass drum (centre-left),
# SHEEP with a guitar, PIG with a flute, HEN in boots, a ROOSTER on the fence post, two DUCKS in a little pond (front right), a sun,
# bunting flags and fluffy clouds.
import bpy, math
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
def _animal(name, c, loc, body, head, eye, wht, bsc=(1.0, 0.8, 0.85), hr=0.2, legm=None, s=1.0):
    g = _grp(name, c, loc)
    _p(sph(name + "_b", 0.32 * s, (0, 0, 0.42 * s), body, c, scale=bsc, seg=18), g)
    hd = _grp(name + "_head", c, (0, -0.22 * s, 0.82 * s), g)
    _p(sph(name + "_h", hr * s, (0, 0, 0), head, c, seg=16), hd)
    _eyes(name + "_e", hd, 0.06 * s, -hr * s * 0.85, 0.045 * s, 0.07 * s, c, eye, wht)
    for k, (lx, ly) in enumerate([(-0.15, -0.12), (0.15, -0.12), (-0.15, 0.12), (0.15, 0.12)]):
        _p(cyl(name + f"_l{k}", 0.05 * s, 0.25 * s, (lx * s, ly * s, 0.12 * s), legm or head, c, 8), g)
    return g, hd

def build_farm(O=Vector((5200, 0, 0))):
    sn = "farm"; c = col(sn)
    W, H = 10.0, 4.4
    sky = M("fm_sky", (0.55, 0.8, 1.0), 0.9, emit=(0.55, 0.8, 1.0), emit_str=0.8)
    box(sn + "_ground", (W, 14, 0.1), (O.x, O.y - 2, -0.05), M("fm_grass", (0.35, 0.7, 0.25), 0.9, bump=0.4), c, 0)
    box(sn + "_stage", (6.4, 3.4, 0.08), (O.x, O.y - 0.9, 0.0), sets2.M_wood("fm_planks", (0.8, 0.6, 0.38), (0.65, 0.45, 0.28)), c, 0.01)
    box(sn + "_sky", (W + 2, 0.1, H + 2), (O.x, O.y + 5.4, H / 2), sky, c, 0)
    for nm, x in (("_left", -W / 2 - 0.5), ("_right", W / 2 + 0.5)):
        box(sn + nm, (0.1, 14, H + 2), (O.x + x, O.y - 2, H / 2), sky, c, 0)
    box(sn + "_front", (W + 2, 0.1, H + 2), (O.x, O.y - 8.6, H / 2), sky, c, 0)
    box(sn + "_top", (W + 2, 14, 0.1), (O.x, O.y - 2, H + 1.4), sky, c, 0)
    hill = M("fm_hill", (0.45, 0.78, 0.35), 0.9)
    for k, (x, r) in enumerate([(-4.2, 2.6), (0.5, 3.4), (4.6, 2.4)]):
        sph(sn + f"_hill{k}", r, (O.x + x, O.y + 5.2, -r * 0.55), hill, c, scale=(1.6, 0.3, 1.0), seg=24)
    sun = M("fm_sun", (1.0, 0.85, 0.2), 0.3, emit=(1.0, 0.85, 0.2), emit_str=3.0)
    sph(sn + "_sun", 0.55, (O.x + 3.6, O.y + 5.2, 3.7), sun, c, scale=(1, 0.2, 1), seg=20)
    cloud = M("fm_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=0.5)
    for k, (x, z) in enumerate([(-3.2, 3.8), (-1.0, 4.2), (1.6, 3.9)]):
        for j in range(3):
            sph(sn + f"_cl{k}{j}", 0.3 + 0.08 * (j == 1), (O.x + x + (j - 1) * 0.35, O.y + 5.1, z + 0.08 * (j == 1)), cloud, c, scale=(1, 0.3, 0.8), seg=12)
    # ---- red barn ----
    red = M("fm_barn", (0.78, 0.12, 0.1), 0.6); wht = M("fm_white", (0.98, 0.97, 0.94), 0.5); roof = M("fm_roof", (0.35, 0.2, 0.15), 0.7)
    BY = O.y + 3.2
    box(sn + "_barn", (4.2, 1.8, 2.8), (O.x, BY + 0.9, 1.4), red, c, 0.02)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=3.05, radius2=0.0, depth=1.3, location=(O.x, BY + 0.9, 3.45))
    o = bpy.context.active_object; o.name = sn + "_roof"
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(roof); o.rotation_euler = (0, 0, math.radians(45)); o.scale = (1.0, 0.45, 1.0)
    for x in (-2.1, 2.1):
        box(sn + f"_trim{x}", (0.1, 0.06, 2.8), (O.x + x, BY - 0.02, 1.4), wht, c, 0.01)
    box(sn + "_trimt", (4.3, 0.06, 0.1), (O.x, BY - 0.02, 2.8), wht, c, 0.01)
    box(sn + "_loft", (0.8, 0.06, 0.7), (O.x, BY - 0.02, 2.35), M("fm_dark", (0.12, 0.06, 0.04), 0.9), c, 0.01)
    box(sn + "_inside", (1.9, 0.05, 1.9), (O.x, BY + 0.02, 0.95), M("fm_inside", (0.95, 0.75, 0.3), 0.8, emit=(1.0, 0.8, 0.35), emit_str=1.2), c, 0)
    doors = []
    for side in (-1, 1):
        hx = O.x + side * 0.95
        d = _grp(sn + f"_door{side}", c, (hx, BY - 0.05, 0.0))
        _p(box(sn + f"_doorb{side}", (0.95, 0.06, 1.9), (-side * 0.475, 0, 0.95), red, c, 0.01), d)
        for k in range(2):
            _p(box(sn + f"_dx{side}{k}", (1.25, 0.04, 0.08), (-side * 0.475, -0.04, 0.95), wht, c, 0.005), d).rotation_euler = (0, math.radians(55 if k else -55), 0)
        _p(box(sn + f"_dfr{side}", (0.95, 0.04, 0.08), (-side * 0.475, -0.04, 1.86), wht, c, 0.005), d)
        doors.append(d)
    _txt(sn + "_sign", "FARM BAND", (O.x, BY - 0.08, 3.05), 0.3, wht, c)
    # bunting
    flag = [M(f"fm_flag{i}", cc, 0.6) for i, cc in enumerate([(1, 0.85, 0.2), (0.2, 0.6, 1.0), (1, 0.4, 0.5), (0.4, 0.85, 0.3)])]
    for k in range(13):
        x = -3.0 + k * 0.5
        _cone(sn + f"_fl{k}", 0.13, 0.0, 0.25, (O.x + x, BY - 0.3, 2.65 - 0.12 * math.sin(math.pi * (k % 6) / 6)), flag[k % 4], c, rot=(math.radians(180), 0, 0), v=3)
    # picket fence along back sides
    for side in (-1, 1):
        for k in range(8):
            x = O.x + side * (2.6 + k * 0.28)
            box(sn + f"_pk{side}{k}", (0.12, 0.05, 0.9), (x, O.y + 2.4, 0.45), wht, c, 0.01)
        box(sn + f"_rail{side}", (2.3, 0.04, 0.08), (O.x + side * 3.6, O.y + 2.38, 0.6), wht, c, 0.005)
    # hay bales
    hay = M("fm_hay", (0.95, 0.8, 0.35), 0.95, bump=0.6, bump_scale=20)
    bales = [(-3.6, 1.5), (-2.3, 1.7), (2.3, 1.7), (3.6, 1.5), (-4.2, -1.8)]
    for k, (x, y) in enumerate(bales):
        box(sn + f"_bale{k}", (0.9, 0.6, 0.5), (O.x + x, O.y + y, 0.25), hay, c, 0.06)
    # ---- animal band ----
    eye = M("fm_eye", (0.03, 0.03, 0.03), 0.3); ew = M("fm_ew", (1, 1, 1), 0.3)
    cowm = M("fm_cow", (0.97, 0.97, 0.95), 0.6); spot = M("fm_spot", (0.08, 0.08, 0.08), 0.6); pink = M("fm_pink", (1.0, 0.65, 0.7), 0.5)
    cow, cowh = _animal(sn + "_cow", c, (O.x - 3.6, O.y + 1.5, 0.5), cowm, cowm, eye, ew, bsc=(1.2, 0.8, 0.85), hr=0.22)
    for k, (x, z) in enumerate([(-0.15, 0.5), (0.18, 0.38), (0.0, 0.62)]):
        _p(sph(sn + f"_cows{k}", 0.09, (x, -0.24, z), spot, c, scale=(1, 0.3, 1), seg=10), cow)
    _p(sph(sn + "_cowsn", 0.11, (0, -0.2, -0.08), pink, c, scale=(1.2, 0.8, 0.8), seg=12), cowh)
    for sx in (-1, 1):
        _p(_cone(sn + f"_horn{sx}", 0.04, 0.0, 0.14, (sx * 0.14, 0, 0.2), M("fm_horn", (0.95, 0.9, 0.75), 0.4), c, rot=(0, math.radians(sx * 25), 0)), cowh)
    drum = _grp(sn + "_drum", c, (O.x - 2.9, O.y + 1.2, 0.0))
    _p(cyl(sn + "_drumb", 0.42, 0.4, (0, 0, 0.62), M("fm_drumb", (0.2, 0.4, 0.9), 0.4, coat=0.5), c, 32, rot=(math.radians(90), 0, 0)), drum)
    drumhead = M("fm_drumh", (0.98, 0.96, 0.9), 0.5, emit=(1, 0.95, 0.8), emit_str=0.1)
    _p(cyl(sn + "_drumh", 0.4, 0.02, (0, -0.21, 0.62), drumhead, c, 32, rot=(math.radians(90), 0, 0)), drum)
    sheepm = M("fm_wool", (0.97, 0.97, 0.97), 0.95, bump=0.8, bump_scale=25); face = M("fm_face", (0.15, 0.12, 0.12), 0.6)
    sheep, sheeph = _animal(sn + "_sheep", c, (O.x - 2.3, O.y + 1.7, 0.5), sheepm, face, eye, ew, bsc=(1.1, 0.9, 1.0), hr=0.17, legm=face)
    guitar = _grp(sn + "_guitar", c, (0.0, -0.36, 0.45), sheep)
    _p(sph(sn + "_gtb", 0.17, (0, 0, 0), M("fm_gtr", (0.9, 0.45, 0.15), 0.4, coat=0.6), c, scale=(1, 0.35, 1.2), seg=14), guitar)
    _p(box(sn + "_gtn", (0.05, 0.03, 0.42), (0.18, 0, 0.22), M("fm_gtn", (0.3, 0.18, 0.1), 0.6), c, 0.01), guitar).rotation_euler = (0, math.radians(-50), 0)
    guitar.rotation_euler = (0, math.radians(-20), 0)
    pigm = M("fm_pig", (1.0, 0.7, 0.75), 0.5)
    pig, pigh = _animal(sn + "_pig", c, (O.x + 2.3, O.y + 1.7, 0.5), pigm, pigm, eye, ew, bsc=(1.15, 0.85, 0.85), hr=0.2)
    _p(cyl(sn + "_snout", 0.08, 0.06, (0, -0.2, -0.04), M("fm_snout", (1.0, 0.55, 0.6), 0.5), c, 16, rot=(math.radians(90), 0, 0)), pigh)
    flute = _p(cyl(sn + "_flute", 0.02, 0.42, (0.2, -0.25, -0.05), M("fm_flute", (0.9, 0.9, 0.95), 0.2, metal=0.9), c, 8, rot=(0, math.radians(80), 0)), pigh)
    henm = M("fm_hen", (0.95, 0.6, 0.25), 0.6); comb = M("fm_comb", (0.95, 0.12, 0.1), 0.5)
    hen = _grp(sn + "_hen", c, (O.x + 3.6, O.y + 1.5, 0.5))
    _p(sph(sn + "_henb", 0.24, (0, 0, 0.4), henm, c, scale=(1.0, 1.1, 0.9), seg=16), hen)
    henh = _grp(sn + "_henhead", c, (0, -0.15, 0.68), hen)
    _p(sph(sn + "_henh", 0.13, (0, 0, 0), henm, c, seg=12), henh)
    _p(_cone(sn + "_beak", 0.04, 0.0, 0.09, (0, -0.15, -0.01), M("fm_beak", (1.0, 0.75, 0.1), 0.4), c, rot=(math.radians(90), 0, 0), v=8), henh)
    _p(sph(sn + "_comb", 0.05, (0, 0, 0.13), comb, c, scale=(0.6, 1.4, 1.0), seg=8), henh)
    _eyes(sn + "_hene", henh, 0.03, -0.11, 0.03, 0.05, c, eye, ew)
    boot = M("fm_boot", (0.3, 0.55, 1.0), 0.4, coat=0.5)
    for sx in (-1, 1):
        _p(cyl(sn + f"_hleg{sx}", 0.02, 0.18, (sx * 0.08, 0, 0.12), M("fm_hleg", (1.0, 0.75, 0.1), 0.5), c, 6), hen)
        _p(box(sn + f"_hboot{sx}", (0.1, 0.16, 0.08), (sx * 0.08, -0.03, 0.04), boot, c, 0.02), hen)
    for sx in (-1, 1):
        _p(sph(sn + f"_wing{sx}", 0.12, (sx * 0.22, 0, 0.42), henm, c, scale=(0.4, 1.0, 0.7), seg=10), hen)
    # rooster on fence post (right)
    post = box(sn + "_post", (0.16, 0.16, 1.1), (O.x + 4.3, O.y + 2.4, 0.55), wht, c, 0.01)
    roo = _grp(sn + "_rooster", c, (O.x + 4.3, O.y + 2.4, 1.1))
    _p(sph(sn + "_roob", 0.18, (0, 0, 0.2), M("fm_roo", (0.75, 0.25, 0.1), 0.5, coat=0.3), c, scale=(1.0, 1.2, 0.9), seg=14), roo)
    rooh = _grp(sn + "_roohead", c, (0, -0.12, 0.42), roo)
    _p(sph(sn + "_rooh", 0.1, (0, 0, 0), M("fm_rooh", (0.95, 0.55, 0.15), 0.5), c, seg=12), rooh)
    _p(sph(sn + "_roocomb", 0.05, (0, 0, 0.11), comb, c, scale=(0.6, 1.6, 1.2), seg=8), rooh)
    _p(_cone(sn + "_roobeak", 0.035, 0.0, 0.08, (0, -0.12, -0.01), M("fm_beak", (1.0, 0.75, 0.1), 0.4), c, rot=(math.radians(90), 0, 0), v=8), rooh)
    _eyes(sn + "_rooe", rooh, 0.03, -0.08, 0.025, 0.045, c, eye, ew)
    for k, cc in enumerate([(0.1, 0.3, 0.2), (0.2, 0.5, 0.9), (0.1, 0.15, 0.1)]):
        _p(sph(sn + f"_tail{k}", 0.09, (0, 0.2, 0.32 + k * 0.06), M(f"fm_tail{k}", cc, 0.4, coat=0.4), c, scale=(0.3, 1.0, 1.6), seg=8), roo).rotation_euler = (math.radians(-30 + 20 * k), 0, 0)
    # pond + ducks (front right)
    PX, PY = O.x + 3.9, O.y - 2.4
    cyl(sn + "_pond", 0.9, 0.04, (PX, PY, 0.02), M("fm_water", (0.25, 0.6, 0.95), 0.05, coat=1.0), c, 32)
    ducks = []
    for k, (dx, dy) in enumerate([(-0.3, 0.1), (0.3, -0.2)]):
        d = _grp(sn + f"_duck{k}", c, (PX + dx, PY + dy, 0.04))
        _p(sph(sn + f"_dkb{k}", 0.15, (0, 0, 0.1), M("fm_duck", (1.0, 0.92, 0.25), 0.5), c, scale=(1.3, 1.0, 0.8), seg=12), d)
        _p(sph(sn + f"_dkh{k}", 0.09, (-0.13, 0, 0.27), M("fm_duck", (1.0, 0.92, 0.25), 0.5), c, seg=10), d)
        _p(_cone(sn + f"_dkbk{k}", 0.035, 0.0, 0.08, (-0.24, 0, 0.26), M("fm_dbeak", (1.0, 0.5, 0.1), 0.4), c, rot=(0, math.radians(-90), 0), v=8), d)
        _eyes(sn + f"_dke{k}", d, 0.31, -0.06, 0.02, 0.035, c, eye, ew, x0=-0.13)
        ducks.append(d)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.97, 0.88))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (0.92, 0.96, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 260, 6.0, c, (1.0, 0.97, 0.9))
    area(sn + "_band", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 1.6, 0.6), 160, 7.0, c, (1.0, 0.95, 0.85))
    SETS[sn] = dict(origin=O, coll=c, doors=doors, cow=cow, cowhead=cowh, drum=drum, drumhead=drumhead, sheep=sheep, guitar=guitar,
                    pig=pig, pighead=pigh, hen=hen, henhead=henh, rooster=roo, roohead=rooh, ducks=ducks, sun=sun, pond=(PX, PY),
                    cams={"farm_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.35), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.4), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:cow": ((O.x - 2.6, O.y - 0.6, 1.5), (O.x - 3.2, O.y + 1.4, 0.95), 28),
                          "insert:pig": ((O.x + 2.6, O.y - 0.6, 1.5), (O.x + 2.9, O.y + 1.6, 0.95), 28),
                          "insert:rooster": ((O.x + 3.4, O.y + 0.6, 1.9), (O.x + 4.3, O.y + 2.4, 1.45), 32),
                          "insert:barn": ((O.x, O.y - 0.2, 2.2), (O.x, BY, 1.4), 24),
                          "insert:pond": ((O.x + 2.7, O.y - 4.0, 1.4), (PX, PY, 0.2), 30)})
    return SETS[sn]

sets2.build_farm = build_farm
