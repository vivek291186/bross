# Song 45: FREEZE, THEN JINGLE! (origin x=8400). Snowy Christmas town square at dusk: snow ground with drifts, a big decorated
# CHRISTMAS TREE behind the kids (stacked cones, baubles, twinkling light strings, glowing star), a SNOWMAN (left) with hat, scarf and
# carrot nose, a pile of GIFT BOXES (right; the top box can lift), a golden BELL ARCH with three swinging bells over the back, two
# cottage fronts with warm windows and roof snow, lamp posts with wreaths, candy canes, and a deep blue night sky box with stars.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, area, col

def _grp(name, c, loc, parent=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    if parent: g.parent = parent
    return g
def _p(o, parent): o.parent = parent; return o
def _cone(name, r1, r2, d, loc, mat, c, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=d, location=loc)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = rot
    bpy.ops.object.shade_smooth() if False else None
    return o
def _torus(name, R, r, loc, mat, c, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, major_segments=40, minor_segments=10)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); o.rotation_euler = rot; return o

def build_xmas(O=Vector((8400, 0, 0))):
    sn = "xmas"; c = col(sn); rnd = random.Random(45)
    W, H = 10.0, 5.0
    sky = M("xm_sky", (0.06, 0.1, 0.32), 0.9, emit=(0.1, 0.16, 0.45), emit_str=0.9)
    for nm, sz, loc in (("_sky", (W + 2, 0.1, H + 5), (O.x, O.y + 5.4, H / 2 + 1.5)), ("_skyl", (0.1, 15, H + 5), (O.x - W / 2 - 0.5, O.y - 1.5, H / 2 + 1.5)),
                        ("_skyr", (0.1, 15, H + 5), (O.x + W / 2 + 0.5, O.y - 1.5, H / 2 + 1.5)), ("_skyf", (W + 2, 0.1, H + 5), (O.x, O.y - 8.6, H / 2 + 1.5)),
                        ("_skyt", (W + 2, 15, 0.1), (O.x, O.y - 1.5, H + 3.95))):
        box(sn + nm, sz, loc, sky, c, 0)
    starm = M("xm_star", (1, 1, 0.9), 0.3, emit=(1, 0.97, 0.85), emit_str=5.0)
    for k in range(70):
        sph(sn + f"_st{k}", rnd.uniform(0.02, 0.045), (O.x + rnd.uniform(-5.6, 5.6), O.y + 5.3, rnd.uniform(3.6, 7.0)), starm, c, seg=6)
    # snow ground + drifts
    snow = M("xm_snow", (0.95, 0.97, 1.0), 0.75, bump=0.6, bump_scale=25, emit=(0.55, 0.6, 0.75), emit_str=0.15)
    box(sn + "_floor", (W + 2, 10.5, 0.2), (O.x, O.y + 0.2, -0.1), snow, c, 0)
    for k, (x, y, r) in enumerate([(-4.6, 3.6, 1.2), (4.5, 3.8, 1.3), (-4.9, -2.5, 0.9), (4.9, -2.0, 1.0), (-2.4, 4.6, 1.0), (2.6, 4.7, 1.1), (0, 5.0, 1.4)]):
        sph(sn + f"_drift{k}", r, (O.x + x, O.y + y, -r * 0.55), snow, c, scale=(1.4, 1, 0.8), seg=20)
    # cottages (back left / back right)
    wallm = [M("xm_wall0", (0.85, 0.35, 0.3), 0.7), M("xm_wall1", (0.35, 0.55, 0.8), 0.7)]
    roofm = M("xm_roof", (0.4, 0.2, 0.15), 0.6); winm = M("xm_win", (1.0, 0.75, 0.35), 0.3, emit=(1.0, 0.7, 0.3), emit_str=3.0)
    for k, sx in enumerate((-1, 1)):
        hx = O.x + sx * 3.6; hy = O.y + 4.4
        box(sn + f"_house{k}", (2.2, 1.2, 2.2), (hx, hy, 1.1), wallm[k], c, 0.03)
        r = box(sn + f"_roofL{k}", (1.35, 1.3, 0.12), (hx - 0.5, hy, 2.55), roofm, c, 0.02); r.rotation_euler = (0, math.radians(40), 0)
        r = box(sn + f"_roofR{k}", (1.35, 1.3, 0.12), (hx + 0.5, hy, 2.55), roofm, c, 0.02); r.rotation_euler = (0, math.radians(-40), 0)
        r = box(sn + f"_rsL{k}", (1.35, 1.32, 0.07), (hx - 0.47, hy, 2.63), snow, c, 0.03); r.rotation_euler = (0, math.radians(40), 0)
        r = box(sn + f"_rsR{k}", (1.35, 1.32, 0.07), (hx + 0.47, hy, 2.63), snow, c, 0.03); r.rotation_euler = (0, math.radians(-40), 0)
        for j, dx in enumerate((-0.55, 0.55)):
            box(sn + f"_win{k}{j}", (0.45, 0.04, 0.5), (hx + dx, hy - 0.61, 1.35), winm, c, 0.01)
        box(sn + f"_door{k}", (0.5, 0.04, 0.9), (hx, hy - 0.61, 0.45), M("xm_door", (0.35, 0.2, 0.1), 0.5), c, 0.01)
        _torus(sn + f"_wreath{k}", 0.16, 0.05, (hx, hy - 0.66, 0.72), M("xm_wreath", (0.1, 0.5, 0.2), 0.7), c, rot=(math.radians(90), 0, 0))
    # christmas tree behind kids
    TX, TY = O.x, O.y + 3.0
    tree = _grp(sn + "_tree", c, (TX, TY, 0))
    needle = M("xm_needle", (0.08, 0.42, 0.18), 0.8, bump=0.6)
    _p(cyl(sn + "_trunk", 0.18, 0.5, (0, 0, 0.25), M("xm_trunk", (0.35, 0.2, 0.1), 0.8), c, 16), tree)
    for k, (r, z, d) in enumerate([(1.35, 1.0, 1.2), (1.1, 1.75, 1.1), (0.85, 2.45, 1.0), (0.55, 3.1, 0.9)]):
        _p(_cone(sn + f"_tier{k}", r, 0.05, d, (0, 0, z), needle, c), tree)
    baubm = [M(f"xm_baub{k}", cc, 0.2, metal=0.4, coat=0.8, emit=cc, emit_str=0.4) for k, cc in enumerate([(0.95, 0.15, 0.15), (1, 0.8, 0.2), (0.2, 0.5, 1.0), (0.9, 0.3, 0.8)])]
    for k in range(26):
        tz = rnd.uniform(0.7, 3.2); rr = (3.6 - tz) * 0.36 + 0.05; a = rnd.uniform(math.radians(200), math.radians(340))
        _p(sph(sn + f"_baub{k}", 0.075, (math.cos(a) * rr, math.sin(a) * rr, tz), baubm[k % 4], c, seg=12), tree)
    lights = [M("xm_lightA", (1, 0.9, 0.5), 0.3, emit=(1, 0.85, 0.4), emit_str=6.0), M("xm_lightB", (0.6, 0.85, 1), 0.3, emit=(0.6, 0.85, 1.0), emit_str=6.0)]
    for k in range(40):
        tz = 0.7 + k * 0.065; rr = (3.6 - tz) * 0.37 + 0.06; a = k * 0.9
        if math.sin(a) > 0.15: continue
        _p(sph(sn + f"_lt{k}", 0.035, (math.cos(a) * rr, math.sin(a) * rr, tz), lights[k % 2], c, seg=6), tree)
    goldm = M("xm_gold", (1.0, 0.8, 0.25), 0.25, metal=0.9, emit=(1.0, 0.8, 0.3), emit_str=1.0)
    tstar = _p(_grp(sn + "_tstar", c, (0, 0, 3.75)), tree)
    _p(_cone(sn + "_ts1", 0.3, 0.0, 0.06, (0, 0, 0), goldm, c, rot=(math.radians(90), 0, 0), v=5), tstar)
    _p(_cone(sn + "_ts2", 0.3, 0.0, 0.06, (0, 0, 0), goldm, c, rot=(math.radians(90), math.radians(36), 0), v=5), tstar)
    # snowman (left)
    SX, SY = O.x - 3.3, O.y + 1.0
    sman = _grp(sn + "_snowman", c, (SX, SY, 0))
    _p(sph(sn + "_sm1", 0.5, (0, 0, 0.45), snow, c, seg=24), sman); _p(sph(sn + "_sm2", 0.36, (0, 0, 1.1), snow, c, seg=24), sman)
    head = _p(sph(sn + "_sm3", 0.26, (0, 0, 1.6), snow, c, seg=24), sman)
    blk = M("xm_coal", (0.05, 0.05, 0.06), 0.5)
    for k, (dx, dz) in enumerate([(-0.09, 1.66), (0.09, 1.66)]):
        _p(sph(sn + f"_smeye{k}", 0.035, (dx, -0.23, dz), blk, c, seg=8), sman)
    for k in range(3):
        _p(sph(sn + f"_smbtn{k}", 0.035, (0, -0.35 + k * 0.0, 1.25 - k * 0.15), blk, c, seg=8), sman)
    _p(_cone(sn + "_smnose", 0.045, 0.0, 0.22, (0, -0.34, 1.58), M("xm_carrot", (1.0, 0.5, 0.1), 0.5), c, rot=(math.radians(90), 0, 0), v=12), sman)
    _p(cyl(sn + "_smhat", 0.17, 0.3, (0, 0, 1.95), blk, c, 20), sman); _p(cyl(sn + "_smbrim", 0.26, 0.03, (0, 0, 1.81), blk, c, 24), sman)
    _p(_torus(sn + "_smscarf", 0.24, 0.06, (0, 0, 1.38), M("xm_scarf", (0.9, 0.15, 0.2), 0.7), c), sman)
    for k, sx in enumerate((-1, 1)):
        a = _p(cyl(sn + f"_smarm{k}", 0.02, 0.6, (sx * 0.55, 0, 1.2), M("xm_stick", (0.35, 0.22, 0.1), 0.8), c, 6), sman); a.rotation_euler = (0, math.radians(sx * 60), 0)
    # gift boxes (right)
    GX, GY = O.x + 3.2, O.y + 1.2
    gcol = [((0.9, 0.15, 0.15), (1, 0.85, 0.2)), ((0.2, 0.55, 0.95), (1, 1, 1)), ((0.2, 0.7, 0.3), (0.95, 0.2, 0.2)), ((0.85, 0.35, 0.85), (1, 0.85, 0.2))]
    gifts = []
    for k, (dx, dy, s, z) in enumerate([(-0.45, 0.0, 0.55, 0.0), (0.35, 0.15, 0.45, 0.0), (0.0, -0.45, 0.4, 0.0), (-0.1, 0.05, 0.38, 0.55)]):
        g = _grp(sn + f"_gift{k}", c, (GX + dx, GY + dy, z))
        bm = M(f"xm_gb{k}", gcol[k][0], 0.5, coat=0.4); rm = M(f"xm_gr{k}", gcol[k][1], 0.4, coat=0.5)
        _p(box(sn + f"_gb{k}", (s, s, s), (0, 0, s / 2), bm, c, 0.015), g)
        _p(box(sn + f"_grx{k}", (s + 0.01, 0.07, s + 0.01), (0, 0, s / 2), rm, c, 0.005), g)
        _p(box(sn + f"_gry{k}", (0.07, s + 0.01, s + 0.01), (0, 0, s / 2), rm, c, 0.005), g)
        _p(_torus(sn + f"_gbow{k}", 0.07, 0.025, (0, 0, s + 0.03), rm, c, rot=(math.radians(90), 0, math.radians(45))), g)
        gifts.append(g)
    # bell arch over the back (between houses)
    archm = M("xm_arch", (0.9, 0.95, 1.0), 0.4)
    for sx in (-1, 1):
        cyl(sn + f"_apost{sx}", 0.07, 3.4, (O.x + sx * 2.1, O.y + 4.2, 1.7), M("xm_cane", (0.95, 0.95, 0.95), 0.3), c, 12)
        for k in range(7):
            cyl(sn + f"_astripe{sx}{k}", 0.075, 0.12, (O.x + sx * 2.1, O.y + 4.2, 0.3 + k * 0.45), M("xm_red", (0.9, 0.1, 0.12), 0.3), c, 12)
    box(sn + "_abar", (4.4, 0.12, 0.14), (O.x, O.y + 4.2, 3.4), M("xm_garland", (0.1, 0.45, 0.2), 0.8, bump=0.8), c, 0.04)
    bells = []
    for k, x in enumerate((-1.2, 0.0, 1.2)):
        b = _grp(sn + f"_bell{k}", c, (O.x + x, O.y + 4.1, 3.33))
        _p(cyl(sn + f"_bstr{k}", 0.01, 0.25, (0, 0, -0.12), M("xm_ribbon", (0.9, 0.1, 0.12), 0.5), c, 6), b)
        _p(_cone(sn + f"_bbody{k}", 0.2, 0.08, 0.32, (0, 0, -0.4), goldm, c, v=24), b)
        _p(sph(sn + f"_bclap{k}", 0.05, (0, 0, -0.58), goldm, c, seg=10), b)
        bells.append(b)
    # lamp posts + candy canes
    lampm = M("xm_lamp", (1.0, 0.85, 0.5), 0.3, emit=(1.0, 0.8, 0.45), emit_str=6.0)
    for k, sx in enumerate((-1, 1)):
        lx = O.x + sx * 4.6; ly = O.y + 0.2
        cyl(sn + f"_lpost{k}", 0.05, 2.4, (lx, ly, 1.2), M("xm_iron", (0.1, 0.1, 0.12), 0.4, metal=0.7), c, 12)
        sph(sn + f"_lglobe{k}", 0.16, (lx, ly, 2.5), lampm, c, seg=14)
        _torus(sn + f"_lwreath{k}", 0.17, 0.05, (lx, ly - 0.06, 1.8), M("xm_wreath2", (0.1, 0.5, 0.2), 0.7), c, rot=(math.radians(90), 0, 0))
    for k, (x, y) in enumerate([(-2.2, 1.6), (2.0, 1.8), (-4.2, -1.0), (4.2, -1.2)]):
        cyl(sn + f"_cane{k}", 0.05, 0.9, (O.x + x, O.y + y, 0.45), M("xm_canew", (0.97, 0.97, 0.97), 0.3), c, 12)
        _torus(sn + f"_caneh{k}", 0.12, 0.05, (O.x + x + 0.12, O.y + y, 0.9), M("xm_red", (0.9, 0.1, 0.12), 0.3), c, rot=(math.radians(90), 0, 0))
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 380, 4.0, c, (1.0, 0.95, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.8, 0.85, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 260, 6.0, c, (0.95, 0.95, 1.0))
    area(sn + "_back", (O.x, O.y - 1.5, 2.8), (O.x, O.y + 3.0, 1.2), 170, 7.0, c, (1.0, 0.92, 0.85))
    SETS[sn] = dict(origin=O, coll=c, tree=tree, tstar=tstar, lights=lights, baubles=baubm, snowman=sman, gifts=gifts, bells=bells, starm=starm,
                    winm=winm, lampm=lampm,
                    cams={"xmas_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.5), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.5), (O.x + 0.1, O.y + 1.0, 1.55), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.5), 20),
                          "insert:tree": ((O.x + 0.9, O.y - 0.4, 2.2), (TX, TY, 2.4), 28),
                          "insert:snowman": ((SX + 1.4, O.y - 1.0, 1.4), (SX, SY, 1.25), 26),
                          "insert:gifts": ((GX - 1.3, O.y - 0.8, 1.2), (GX, GY, 0.55), 26),
                          "insert:bells": ((O.x + 0.4, O.y + 0.6, 2.6), (O.x, O.y + 4.1, 3.0), 30)})
    return SETS[sn]

sets2.build_xmas = build_xmas
