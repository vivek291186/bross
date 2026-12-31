# Song 39: ELEPHANT PARADE circus ground (origin x=6000). A red/white striped BIG TOP backdrop with gold trim and a star-spangled
# entrance curtain, a ring curb around the kids, THREE ELEPHANTS (Mama, Papa, Baby) on a parade platform behind the kids that stomp
# and raise their trunks, a RINGMASTER podium with a giant top hat, a BIG BASS DRUM, a LION on a pedestal, a cluster of BALLOONS that
# can fly away, bunting, and two spotlight towers.
import bpy, math
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col

def _grp(name, c, loc, parent=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    if parent: g.parent = parent
    return g
def _p(o, parent): o.parent = parent; return o
def _cone(name, r1, r2, d, loc, mat, c, rot=(0, 0, 0), v=16):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=d, location=loc)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = rot; return o
def _txt(name, body, loc, size, mat, c, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.02
    t = bpy.data.objects.new(name, cu); c.objects.link(t); t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t
def _eyes(name, g, z, y, r, sep, c, eye, wht, x0=0.0):
    for sx in (-1, 1):
        _p(sph(name + f"_ew{sx}", r, (x0 + sx * sep, y, z), wht, c, seg=10), g)
        _p(sph(name + f"_ep{sx}", r * 0.55, (x0 + sx * sep, y - r * 0.7, z), eye, c, seg=8), g)

def _elephant(name, c, loc, s, skin, eye, wht, hatm=None):
    g = _grp(name, c, loc)
    _p(sph(name + "_b", 0.5 * s, (0, 0.1 * s, 0.75 * s), skin, c, scale=(1.0, 1.25, 0.85), seg=24), g)
    head = _grp(name + "_head", c, (0, -0.48 * s, 1.0 * s), g)
    _p(sph(name + "_h", 0.34 * s, (0, 0, 0), skin, c, seg=20), head)
    for sx in (-1, 1):
        _p(sph(name + f"_ear{sx}", 0.3 * s, (sx * 0.33 * s, 0.08 * s, 0.02 * s), skin, c, scale=(0.9, 0.18, 1.1), seg=14), head)
        _p(sph(name + f"_earin{sx}", 0.2 * s, (sx * 0.33 * s, 0.03 * s, 0.0), M("pa_earin", (1.0, 0.7, 0.75), 0.6), c, scale=(0.9, 0.15, 1.1), seg=12), head)
    _eyes(name + "_e", head, 0.08 * s, -0.27 * s, 0.06 * s, 0.13 * s, c, eye, wht)
    trunk = _grp(name + "_trunk", c, (0, -0.28 * s, -0.08 * s), head)
    for k in range(5):
        _p(sph(name + f"_tr{k}", (0.11 - k * 0.012) * s, (0, -0.04 * s * k, -0.13 * s * k), skin, c, seg=12), trunk)
    for k, (lx, ly) in enumerate([(-0.26, -0.25), (0.26, -0.25), (-0.26, 0.42), (0.26, 0.42)]):
        _p(cyl(name + f"_leg{k}", 0.14 * s, 0.5 * s, (lx * s, ly * s, 0.25 * s), skin, c, 14), g)
        _p(cyl(name + f"_toe{k}", 0.145 * s, 0.05 * s, (lx * s, ly * s, 0.025 * s), M("pa_toe", (0.95, 0.92, 0.85), 0.5), c, 14), g)
    if hatm:
        _p(_cone(name + "_hat", 0.12 * s, 0.0, 0.3 * s, (0, 0, 0.42 * s), hatm, c), head)
        _p(sph(name + "_pom", 0.05 * s, (0, 0, 0.58 * s), M("pa_pom", (1, 0.95, 0.3), 0.4), c, seg=8), head)
    blanket = M(f"pa_blk_{name[-4:]}", (0.9, 0.15, 0.3), 0.5, coat=0.3)
    _p(box(name + "_blk", (0.75 * s, 0.7 * s, 0.05 * s), (0, 0.1 * s, 1.18 * s), blanket, c, 0.02), g)
    return g, head, trunk

def build_parade(O=Vector((6000, 0, 0))):
    sn = "parade"; c = col(sn)
    W, H = 10.0, 4.6
    red = M("pa_red", (0.88, 0.1, 0.12), 0.55); wht = M("pa_white", (0.98, 0.96, 0.92), 0.55); gold = M("pa_gold", (1.0, 0.75, 0.2), 0.3, metal=0.6)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2, -0.05), M("pa_sand", (0.92, 0.78, 0.55), 0.9, bump=0.4), c, 0)
    cyl(sn + "_ring", 2.9, 0.06, (O.x, O.y - 0.9, 0.0), M("pa_ringfloor", (0.85, 0.2, 0.25), 0.7), c, 64)
    cyl(sn + "_curb", 3.05, 0.25, (O.x, O.y - 0.9, 0.12), gold, c, 64)
    cyl(sn + "_curbin", 2.95, 0.3, (O.x, O.y - 0.9, 0.12), M("pa_ringfloor", (0.85, 0.2, 0.25), 0.7), c, 64)
    # striped big-top back + side walls
    for k in range(20):
        x = -W / 2 + 0.25 + k * 0.5
        box(sn + f"_st{k}", (0.5, 0.1, H), (O.x + x, O.y + 3.6, H / 2), red if k % 2 == 0 else wht, c, 0)
    for side in (-1, 1):
        for k in range(28):
            y = -8.2 + k * 0.5
            box(sn + f"_sw{side}{k}", (0.1, 0.5, H), (O.x + side * W / 2, O.y + y + 0.25, H / 2), red if k % 2 == 0 else wht, c, 0)
    box(sn + "_front", (W, 0.1, H), (O.x, O.y - 8.4, H / 2), red, c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2, H + 0.05), M("pa_ceil", (0.2, 0.05, 0.15), 0.9), c, 0)
    box(sn + "_trim", (W, 0.12, 0.25), (O.x, O.y + 3.52, 3.9), gold, c, 0.02)
    # entrance curtain with stars
    navy = M("pa_navy", (0.1, 0.12, 0.45), 0.7); star = M("pa_star", (1.0, 0.85, 0.25), 0.3, emit=(1.0, 0.85, 0.3), emit_str=1.5)
    box(sn + "_curtain", (2.4, 0.06, 2.7), (O.x, O.y + 3.52, 1.35), navy, c, 0.02)
    for k, (x, z) in enumerate([(-0.7, 2.2), (0.0, 2.5), (0.7, 2.2), (-0.4, 1.4), (0.4, 1.4), (0.0, 0.7)]):
        _cone(sn + f"_cst{k}", 0.13, 0.13, 0.03, (O.x + x, O.y + 3.47, z), star, c, rot=(math.radians(90), 0, 0), v=5)
    signb = M("pa_signb", (1.0, 0.85, 0.2), 0.3, emit=(1.0, 0.8, 0.2), emit_str=0.8)
    _txt(sn + "_sign", "ELEPHANT PARADE", (O.x, O.y + 3.45, 3.3), 0.36, signb, c)
    # bunting
    flag = [M(f"pa_flag{i}", cc, 0.6) for i, cc in enumerate([(1, 0.85, 0.2), (0.2, 0.6, 1.0), (0.95, 0.2, 0.3), (0.4, 0.85, 0.3)])]
    for k in range(17):
        x = -4.0 + k * 0.5
        _cone(sn + f"_fl{k}", 0.13, 0.0, 0.25, (O.x + x, O.y + 3.3, 4.2 - 0.18 * math.sin(math.pi * (k % 8) / 8)), flag[k % 4], c, rot=(math.radians(180), 0, 0), v=3)
    # ---- parade platform + three elephants ----
    box(sn + "_platform", (7.4, 1.4, 0.3), (O.x, O.y + 2.5, 0.15), gold, c, 0.03)
    skin = M("pa_skin", (0.62, 0.66, 0.75), 0.75, bump=0.3); eye = M("pa_eye", (0.03, 0.03, 0.03), 0.3); ew = M("pa_ew", (1, 1, 1), 0.3)
    hatm = M("pa_hat", (0.95, 0.2, 0.4), 0.4, coat=0.4)
    ele = []
    for k, (x, s) in enumerate([(-2.6, 1.15), (2.6, 1.05), (-1.25, 0.65)]):
        g, hd, tr = _elephant(sn + f"_ele{k}", c, (O.x + x, O.y + 2.5, 0.3), s, skin, eye, ew, hatm if k == 2 else None)
        ele.append((g, hd, tr))
    # ---- ringmaster podium + giant hat (right) ----
    PX, PY = O.x + 1.3, O.y + 2.5
    cyl(sn + "_podium", 0.45, 0.7, (PX, PY, 0.65), red, c, 24)
    cyl(sn + "_podtop", 0.5, 0.06, (PX, PY, 1.02), gold, c, 24)
    hat = _grp(sn + "_tophat", c, (PX, PY, 1.05))
    blk = M("pa_black", (0.05, 0.05, 0.06), 0.4, coat=0.5)
    _p(cyl(sn + "_hatbrim", 0.38, 0.04, (0, 0, 0.02), blk, c, 24), hat)
    _p(cyl(sn + "_hatcrown", 0.24, 0.5, (0, 0, 0.28), blk, c, 24), hat)
    _p(cyl(sn + "_hatband", 0.245, 0.08, (0, 0, 0.1), red, c, 24), hat)
    # ---- big bass drum (left front) ----
    DX, DY = O.x - 3.9, O.y - 1.4
    drum = _grp(sn + "_drum", c, (DX, DY, 0))
    _p(cyl(sn + "_drumb", 0.55, 0.5, (0, 0, 0.6), red, c, 32, rot=(0, math.radians(90), 0)), drum)
    drumhead = M("pa_drumh", (0.98, 0.96, 0.9), 0.5, emit=(1, 0.95, 0.8), emit_str=0.1)
    for sx in (-1, 1):
        _p(cyl(sn + f"_drumh{sx}", 0.53, 0.02, (sx * 0.26, 0, 0.6), drumhead, c, 32, rot=(0, math.radians(90), 0)), drum)
        _p(cyl(sn + f"_drumr{sx}", 0.56, 0.05, (sx * 0.25, 0, 0.6), gold, c, 32, rot=(0, math.radians(90), 0)), drum)
    _txt(sn + "_drumtxt", "BOOM", (DX, DY - 0.56, 0.62), 0.16, gold, c)
    # ---- lion on a pedestal (right front) ----
    LX, LY = O.x + 3.9, O.y - 1.2
    cyl(sn + "_ped", 0.45, 0.6, (LX, LY, 0.3), M("pa_ped", (0.25, 0.4, 0.95), 0.4, coat=0.5), c, 24)
    cyl(sn + "_pedtop", 0.48, 0.05, (LX, LY, 0.62), gold, c, 24)
    lion = _grp(sn + "_lion", c, (LX, LY, 0.64))
    lfur = M("pa_lion", (0.95, 0.68, 0.25), 0.7); mane = M("pa_mane", (0.7, 0.32, 0.08), 0.9, bump=0.6)
    _p(sph(sn + "_lb", 0.28, (0, 0.08, 0.3), lfur, c, scale=(0.9, 1.1, 1.0), seg=16), lion)
    lh = _grp(sn + "_lionhead", c, (0, -0.15, 0.65), lion)
    _p(sph(sn + "_lmane", 0.27, (0, 0.04, 0), mane, c, seg=18), lh)
    _p(sph(sn + "_lface", 0.19, (0, -0.1, 0), lfur, c, seg=16), lh)
    _p(sph(sn + "_lnose", 0.05, (0, -0.28, -0.03), M("pa_lnose", (0.4, 0.2, 0.15), 0.5), c, seg=8), lh)
    _eyes(sn + "_le", lh, 0.06, -0.25, 0.04, 0.07, c, eye, ew)
    # ---- balloons (back right corner) ----
    bal = []
    for k, (dx, dz, cc) in enumerate([(0, 0, (0.95, 0.2, 0.25)), (0.3, 0.2, (0.3, 0.8, 0.35)), (-0.3, 0.25, (0.25, 0.5, 1.0)), (0.1, 0.5, (1.0, 0.8, 0.2)), (-0.15, 0.7, (0.9, 0.4, 0.9))]):
        g = _grp(sn + f"_bal{k}", c, (O.x + 3.9 + dx, O.y + 2.4, 2.4 + dz))
        _p(sph(sn + f"_balb{k}", 0.24, (0, 0, 0), M(f"pa_bal{k}", cc, 0.2, coat=0.8), c, scale=(1, 1, 1.15), seg=16), g)
        _p(cyl(sn + f"_bals{k}", 0.004, 1.2, (0, 0, -0.85), wht, c, 4), g)
        bal.append(g)
    # spotlights
    spots = []
    for side in (-1, 1):
        box(sn + f"_tower{side}", (0.15, 0.15, 3.4), (O.x + side * 4.6, O.y + 2.9, 1.7), M("pa_metal", (0.3, 0.3, 0.35), 0.4, metal=0.8), c, 0.01)
        sm = M(f"pa_spot{side}", (1, 1, 0.9), 0.2, emit=(1, 0.95, 0.8), emit_str=4.0)
        spots.append(sm)
        cyl(sn + f"_lamp{side}", 0.2, 0.3, (O.x + side * 4.6, O.y + 2.7, 3.45), sm, c, 16, rot=(math.radians(60), 0, 0))
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.96, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (0.95, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H - 0.1), (O.x, O.y - 0.4, 0), 260, 6.0, c, (1.0, 0.95, 0.9))
    area(sn + "_back", (O.x, O.y - 0.5, 3.6), (O.x, O.y + 2.6, 1.0), 220, 7.0, c, (1.0, 0.92, 0.8))
    SETS[sn] = dict(origin=O, coll=c, elephants=ele, hat=hat, drum=drum, drumhead=drumhead, lion=lion, lionhead=lh, balloons=bal,
                    spots=spots, star=star,
                    cams={"parade_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.4), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.6), (O.x, O.y + 0.4, 0.5), 20),
                          "insert:elephants": ((O.x - 1.2, O.y - 0.1, 2.4), (O.x - 1.9, O.y + 2.5, 1.2), 22),
                          "insert:hat": ((PX + 0.6, O.y + 0.5, 2.0), (PX, PY, 1.35), 30),
                          "insert:lion": ((LX - 0.6, LY + 1.6, 2.1), (LX, LY, 1.1), 30),
                          "insert:balloons": ((O.x + 3.0, O.y + 0.4, 2.6), (O.x + 3.9, O.y + 2.4, 2.8), 30)})
    return SETS[sn]

sets2.build_parade = build_parade
