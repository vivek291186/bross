# Song 44: RIDE TO THE MOON (origin x=8000). The kids dance ON the moon: a grey cratered moon surface, a deep-space sky box full of
# twinkling stars, a big blue-green EARTH and a ringed PLANET in the sky, a shiny toy ROCKET (left) that blasts off and lands, a
# RAINBOW arch behind, puffy CLOUDS far below the moon edge (front), a smiling SUN (right, far), a COMET that streaks across, a flag,
# and a few floating BALLOONS.
import bpy, math, random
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
def _torus(name, R, r, loc, mat, c, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, major_segments=48, minor_segments=10)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = rot; return o

def build_moonride(O=Vector((8000, 0, 0))):
    sn = "moonride"; c = col(sn); rnd = random.Random(44)
    W, H = 10.0, 5.0
    night = M("mr_space", (0.03, 0.03, 0.12), 0.9, emit=(0.05, 0.04, 0.18), emit_str=0.7)
    for nm, sz, loc in (("_sky", (W + 2, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5)), ("_skyl", (0.1, 15, H + 5), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 1.5)),
                        ("_skyr", (0.1, 15, H + 5), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 1.5)), ("_skyf", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 3.95))):
        box(sn + nm, sz, loc, night, c, 0)
    # stars (two twinkle groups with own materials)
    stars = [M("mr_starA", (1, 1, 0.9), 0.3, emit=(1, 0.97, 0.85), emit_str=6.0), M("mr_starB", (0.85, 0.9, 1), 0.3, emit=(0.8, 0.9, 1.0), emit_str=6.0)]
    for k in range(90):
        x = rnd.uniform(-5.6, 5.6); z = rnd.uniform(1.6, 6.5)
        sph(sn + f"_st{k}", rnd.uniform(0.02, 0.055), (O.x + x, O.y + 5.3, z), stars[k % 2], c, seg=6)
    for k in range(30):
        y = rnd.uniform(-6, 4); z = rnd.uniform(1.5, 6)
        for sx in (-1, 1):
            sph(sn + f"_sts{sx}{k}", rnd.uniform(0.02, 0.04), (O.x + sx * 5.4, O.y + y, z), stars[k % 2], c, seg=6)
    # big star-shaped twinkle stars (5-point flat) on the back wall
    bigstar = M("mr_bigstar", (1.0, 0.9, 0.3), 0.3, emit=(1.0, 0.85, 0.25), emit_str=4.0)
    bigs = []
    for k, (x, z) in enumerate([(-3.0, 4.4), (-0.4, 5.0), (1.8, 4.6), (-4.3, 2.9), (4.2, 2.7)]):
        s = _cone(sn + f"_bstar{k}", 0.22, 0.0, 0.05, (O.x + x, O.y + 5.25, z), bigstar, c, rot=(math.radians(90), 0, 0), v=5)
        s2 = _cone(sn + f"_bstarb{k}", 0.22, 0.0, 0.05, (O.x + x, O.y + 5.25, z), bigstar, c, rot=(math.radians(90), math.radians(36), 0), v=5)
        bigs.append((s, s2))
    # moon surface floor + craters
    rock = M("mr_rock", (0.62, 0.62, 0.66), 0.95, bump=1.2, bump_scale=18); crater = M("mr_crater", (0.45, 0.45, 0.5), 0.95, bump=1.0)
    box(sn + "_floor", (W + 2, 10.5, 0.2), (O.x, O.y + 0.2, -0.1), rock, c, 0)
    sph(sn + "_horizon", 7.0, (O.x, O.y + 2.5, -6.75), rock, c, scale=(1.0, 0.55, 1.0), seg=48)
    for k, (x, y, r) in enumerate([(-2.6, 1.2, 0.5), (2.9, 1.4, 0.6), (-1.2, 2.6, 0.4), (1.4, 2.4, 0.35), (3.6, -0.6, 0.45), (-3.4, -1.6, 0.4)]):
        _torus(sn + f"_cr{k}", r, r * 0.18, (O.x + x, O.y + y, 0.02), crater, c)
        cyl(sn + f"_crb{k}", r * 0.9, 0.02, (O.x + x, O.y + y, 0.0), crater, c, 24)
    # clouds far below (in front of the moon edge, visible low at sides)
    cloud = M("mr_cloud", (1, 1, 1), 0.9, emit=(0.9, 0.92, 1.0), emit_str=0.6)
    for k, (x, y) in enumerate([(-4.6, -3.5), (4.6, -3.2), (-4.9, 1.0), (4.9, 1.6)]):
        for j in range(3):
            sph(sn + f"_cl{k}{j}", 0.35 + 0.1 * (j == 1), (O.x + x, O.y + y + (j - 1) * 0.45, 0.15 + 0.1 * (j == 1)), cloud, c, scale=(0.8, 1, 0.6), seg=12)
    # earth + ringed planet + sun
    sea = M("mr_earth", (0.15, 0.45, 0.95), 0.4, emit=(0.1, 0.3, 0.8), emit_str=0.6); land = M("mr_land", (0.25, 0.75, 0.3), 0.6, emit=(0.15, 0.5, 0.15), emit_str=0.4)
    EX, EZ = O.x - 2.8, 4.2
    sph(sn + "_earth", 0.85, (O.x - 2.8, O.y + 5.1, EZ), sea, c, scale=(1, 0.25, 1), seg=28)
    for k, (dx, dz, r) in enumerate([(-0.3, 0.25, 0.3), (0.35, -0.2, 0.25), (0.1, 0.45, 0.18), (-0.25, -0.4, 0.2)]):
        sph(sn + f"_land{k}", r, (EX + dx, O.y + 4.98, EZ + dz), land, c, scale=(1.3, 0.2, 0.8), seg=12)
    pl = M("mr_planet", (0.95, 0.6, 0.3), 0.5, emit=(0.8, 0.45, 0.2), emit_str=0.6); ringm = M("mr_ring", (0.95, 0.85, 0.55), 0.4, emit=(0.9, 0.8, 0.5), emit_str=0.8)
    planet = _grp(sn + "_planet", c, (O.x + 3.2, O.y + 5.0, 4.6))
    _p(sph(sn + "_plb", 0.5, (0, 0, 0), pl, c, seg=24), planet)
    _p(_torus(sn + "_plr", 0.8, 0.05, (0, 0, 0), ringm, c, rot=(math.radians(70), math.radians(18), 0)), planet)
    sunm = M("mr_sun", (1.0, 0.8, 0.2), 0.3, emit=(1.0, 0.8, 0.2), emit_str=4.0)
    sun = sph(sn + "_sun", 0.45, (O.x + 4.6, O.y + 5.2, 5.6), sunm, c, scale=(1, 0.2, 1), seg=20)
    # rainbow arch behind (half under the moon floor)
    rb = []
    for k, cc in enumerate([(1, 0.2, 0.2), (1, 0.55, 0.1), (1, 0.9, 0.2), (0.3, 0.85, 0.3), (0.25, 0.5, 1.0), (0.6, 0.3, 0.95)]):
        m = M(f"mr_rb{k}", cc, 0.5, emit=cc, emit_str=0.8)
        rb.append(_torus(sn + f"_rb{k}", 3.3 - k * 0.16, 0.08, (O.x, O.y + 4.6, -0.3), m, c, rot=(math.radians(90), 0, 0)))
    # toy rocket (left)
    RX, RY = O.x - 3.5, O.y + 1.2
    rocket = _grp(sn + "_rocket", c, (RX, RY, 0.0))
    body = M("mr_rbody", (0.95, 0.95, 0.97), 0.25, metal=0.4, coat=0.6); redm = M("mr_rred", (0.9, 0.15, 0.15), 0.35, coat=0.5)
    _p(cyl(sn + "_rbody", 0.38, 1.6, (0, 0, 1.15), body, c, 32), rocket)
    _p(_cone(sn + "_rnose", 0.38, 0.0, 0.7, (0, 0, 2.3), redm, c, v=32), rocket)
    _p(cyl(sn + "_rwin", 0.15, 0.06, (0, -0.37, 1.5), M("mr_win", (0.4, 0.75, 1.0), 0.1, emit=(0.4, 0.75, 1.0), emit_str=1.5), c, 24, rot=(math.radians(90), 0, 0)), rocket)
    _torus(sn + "_rwinr", 0.16, 0.025, (0, 0, 0), M("mr_gold", (1, 0.8, 0.3), 0.3, metal=0.9), c, rot=(math.radians(90), 0, 0)).parent = rocket
    bpy.data.objects[sn + "_rwinr"].location = (0, -0.38, 1.5)
    for k in range(3):
        a = k * 2 * math.pi / 3
        f = _p(box(sn + f"_rfin{k}", (0.06, 0.4, 0.55), (math.sin(a) * 0.42, math.cos(a) * 0.42, 0.55), redm, c, 0.02), rocket); f.rotation_euler = (0, 0, -a)
    _p(cyl(sn + "_rnoz", 0.24, 0.2, (0, 0, 0.3), M("mr_noz", (0.3, 0.3, 0.35), 0.4, metal=0.8), c, 24), rocket)
    flame = M("mr_flame", (1.0, 0.6, 0.1), 0.3, emit=(1.0, 0.55, 0.1), emit_str=8.0)
    fl = _p(_cone(sn + "_rflame", 0.2, 0.0, 0.6, (0, 0, -0.05), flame, c, rot=(math.radians(180), 0, 0), v=16), rocket); fl.scale = (0.001, 0.001, 0.001)
    cyl(sn + "_pad", 0.7, 0.06, (RX, RY, 0.03), M("mr_pad", (0.35, 0.35, 0.4), 0.6, metal=0.5), c, 32)
    # flag (right)
    cyl(sn + "_fpole", 0.025, 1.6, (O.x + 3.4, O.y + 1.6, 0.8), M("mr_pole", (0.85, 0.85, 0.9), 0.3, metal=0.9), c, 8)
    flag = box(sn + "_flag", (0.7, 0.02, 0.45), (O.x + 3.75, O.y + 1.6, 1.38), M("mr_flag", (0.2, 0.6, 1.0), 0.5), c, 0.01)
    sph(sn + "_fstar", 0.1, (O.x + 3.75, O.y + 1.58, 1.38), bigstar, c, scale=(1, 0.3, 1), seg=8)
    # comet (starts off right, streaks across on cue)
    comet = _grp(sn + "_comet", c, (O.x + 7.0, O.y + 5.0, 5.4))
    _p(sph(sn + "_comh", 0.16, (0, 0, 0), M("mr_comet", (0.8, 0.95, 1.0), 0.2, emit=(0.8, 0.95, 1.0), emit_str=10.0), c, seg=12), comet)
    _p(_cone(sn + "_comt", 0.14, 0.0, 1.2, (0.65, 0, 0.12), M("mr_tail", (0.6, 0.8, 1.0), 0.2, emit=(0.6, 0.8, 1.0), emit_str=4.0), c, rot=(0, math.radians(-80), 0)), comet)
    # floating balloons
    balls = []
    for k, (x, y, cc) in enumerate([(-2.0, 2.0, (1, 0.3, 0.4)), (2.2, 2.2, (0.3, 0.7, 1.0)), (0.6, 2.8, (1, 0.85, 0.2))]):
        g = _grp(sn + f"_bal{k}", c, (O.x + x, O.y + y, 2.4 + 0.2 * k))
        _p(sph(sn + f"_balb{k}", 0.22, (0, 0, 0), M(f"mr_bal{k}", cc, 0.2, coat=0.8), c, scale=(1, 1, 1.2), seg=16), g)
        _p(cyl(sn + f"_bals{k}", 0.004, 0.8, (0, 0, -0.65), M("mr_str", (0.95, 0.95, 0.95), 0.5), c, 4), g)
        balls.append(g)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 360, 4.0, c, (0.95, 0.95, 1.0))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 200, 3.0, c, (0.8, 0.85, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 240, 6.0, c, (0.95, 0.95, 1.0))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 2.0, 0.6), 150, 7.0, c, (0.9, 0.9, 1.0))
    SETS[sn] = dict(origin=O, coll=c, rocket=rocket, flame=fl, comet=comet, balloons=balls, rainbow=rb, planet=planet, sun=sun, stars=stars,
                    bigstars=bigs, flag=flag, pad=(RX, RY),
                    cams={"moon_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.45), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:rocket": ((RX + 1.6, O.y - 0.5, 1.6), (RX, RY, 1.4), 26),
                          "insert:earth": ((O.x - 1.0, O.y - 0.3, 2.4), (EX, O.y + 5.0, EZ), 30),
                          "insert:planet": ((O.x + 1.2, O.y - 0.3, 2.6), (O.x + 3.2, O.y + 5.0, 4.6), 30),
                          "insert:flag": ((O.x + 2.2, O.y - 0.5, 1.5), (O.x + 3.6, O.y + 1.6, 1.2), 30)})
    return SETS[sn]

sets2.build_moonride = build_moonride
