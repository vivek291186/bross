# Eight brand new sets (1 Jan 2027), one per re-made song, none used before:
#  buildsite (102 Busy Builders)   sunflower (103 Hide and Seek)   circus (104 A to Z Parade)   cloudland (106 Big Feelings)
#  icelake (107 Snow Angel Shapes)  duckpond (109 Five Little Ducks) robotfactory (112 Tidy Up Robot)  townsquare (113 Thank You)
# Kids stand at y -1.1 .. -1.5, x -1.7 .. 1.7 in every set; cameras follow the picnic set conventions.
import bpy, math, random
from mathutils import Vector
import sets2, sets_park
from sets2 import SETS, M, M_wood, box, cyl, sph, plane, area, col

def _sky(sn, O, c, top, bottom, strength=2.6):
    skym = sets2.M_sky_window(sn + "_skym", top=top, bottom=bottom, strength=strength, trees=False)
    plane(sn + "_sky", (400, 160), (O.x, O.y + 120, 40), skym, c, rot=(math.radians(90), 0, 0))
    for sx in (-1, 1): plane(sn + f"_sky{sx}", (300, 160), (O.x + 120 * sx, O.y + 30, 40), skym, c, rot=(math.radians(90), 0, math.radians(90)))
def _sun(sn, O, c, energy=4.5, color=(1.0, 0.95, 0.85), rx=45, rz=-25):
    s = bpy.data.objects.new(sn + "_sunlight", bpy.data.lights.new(sn + "_sunlight", "SUN")); c.objects.link(s)
    s.data.energy = energy; s.data.color = color; s.data.angle = math.radians(2.5); s.location = (O.x, O.y, 10); s.rotation_euler = (math.radians(rx), 0, math.radians(rz)); return s
def _fills(sn, O, c, sky=600, front=350, skyc=(0.75, 0.85, 1.0), frontc=(1.0, 0.95, 0.9)):
    area(sn + "_skyfill", (O.x, O.y - 4, 6.0), (O.x, O.y + 2, 0.5), sky, 8.0, c, skyc)
    area(sn + "_front", (O.x + 2.0, O.y - 5.0, 2.5), (O.x, O.y + 1.0, 0.9), front, 4.0, c, frontc)
def _cams(wide, O, extra):
    d = {wide: ((O.x, O.y - 4.4, 1.45), (O.x, O.y + 1.2, 1.0), 26),
         "low_wide": ((O.x - 1.2, O.y - 4.3, 0.45), (O.x + 0.2, O.y + 1.4, 1.2), 24),
         "high_wide": ((O.x, O.y - 4.7, 2.8), (O.x, O.y + 0.6, 0.5), 26)}
    d.update(extra); return d
def _clouds(sn, O, c, rnd, n=8, mat=None, zr=(16, 30)):
    cm = mat or M(sn + "_cloud", (1, 1, 1), 0.9, emit=(1, 1, 1), emit_str=0.9); out = []
    for i in range(n):
        g = bpy.data.objects.new(sn + f"_cloud{i}", None); c.objects.link(g)
        g.location = (O.x + rnd.uniform(-80, 80), O.y + rnd.uniform(60, 110), rnd.uniform(*zr))
        for j in range(5):
            s = sph(sn + f"_cl{i}_{j}", rnd.uniform(2.5, 5.0), (rnd.uniform(-5, 5), rnd.uniform(-2, 2), rnd.uniform(-1, 1.5)), cm, c, seg=12, scale=(1.4, 1.0, 0.7)); s.parent = g
        out.append(g)
    return out
def _cone(name, r1, r2, d, loc, mat, c, verts=24, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=d, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); return o
def _torus(name, R, r, loc, mat, c, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(mat); return o
def _empty(name, loc, c):
    e = bpy.data.objects.new(name, None); c.objects.link(e); e.location = loc; return e

# 1 ---------------------------------------------------------------- BUILD SITE: toy construction yard on a sunny hill
def build_buildsite(O=Vector((13000, 0, 0))):
    sn = "buildsite"; c = col(sn); rnd = random.Random(102)
    cyl(sn + "_ground", 70, 0.2, (O.x, O.y + 8, -0.1), M("bs_grass", (0.42, 0.66, 0.25), 0.9, bump=0.8, bump_scale=22), c, 96, bevel=0)
    cyl(sn + "_yard", 6.5, 0.03, (O.x, O.y + 0.6, 0.0), M("bs_sand", (0.86, 0.72, 0.5), 0.95, bump=1.0, bump_scale=40), c, 64, bevel=0)
    _sky(sn, O, c, (0.3, 0.6, 1.0), (0.9, 0.95, 1.0)); _clouds(sn, O, c, rnd)
    sph(sn + "_sunball", 4.0, (O.x + 30, O.y + 110, 46.0), M("bs_sun", (1, 1, 0.9), 0.5, emit=(1.0, 0.95, 0.8), emit_str=14.0), c)
    for i, (x, y, r, h) in enumerate([(-16, 24, 12, 4.0), (6, 32, 16, 5.0), (24, 22, 11, 3.5)]):
        sph(sn + f"_hill{i}", r, (O.x + x, O.y + y, -r + h), M("bs_hill", (0.33, 0.58, 0.22), 0.9), c, seg=40, scale=(1.6, 1, 1))
    yel = M("bs_yel", (1.0, 0.78, 0.08), 0.45, coat=0.3); blk = M("bs_blk", (0.08, 0.08, 0.09), 0.5); steel = M("bs_steel", (0.6, 0.62, 0.66), 0.35, metal=0.8)
    # tower crane (back left)
    CX, CY = O.x - 3.6, O.y + 4.0
    for k in range(9): box(sn + f"_mast{k}", (0.5, 0.5, 0.62), (CX, CY, 0.31 + 0.62 * k), yel, c, 0.02)
    jib = _empty(sn + "_jib", (CX, CY, 5.7), c)
    box(sn + "_jibarm", (6.0, 0.35, 0.35), (1.8, 0, 0), yel, c, 0.02).parent = jib
    box(sn + "_counter", (1.2, 0.55, 0.5), (-1.3, 0, -0.2), M("bs_conc", (0.6, 0.6, 0.58), 0.9), c, 0.03).parent = jib
    box(sn + "_cab", (0.7, 0.7, 0.6), (0.0, -0.45, -0.3), M("bs_cab", (0.9, 0.2, 0.15), 0.4), c, 0.04).parent = jib
    hook = _empty(sn + "_hook", (CX + 4.2, CY, 3.2), c)
    cyl(sn + "_cable", 0.012, 2.5, (0, 0, 1.25), blk, c, 6).parent = hook
    box(sn + "_hookb", (0.18, 0.18, 0.22), (0, 0, 0), blk, c, 0.03).parent = hook
    # scaffolding + half built wall (back right)
    for i in range(4):
        for z in (0, 1.2, 2.4):
            box(sn + f"_scb{i}_{z}", (0.05, 0.05, 1.2), (O.x + 1.6 + 1.0 * i, O.y + 3.5, z + 0.6), steel, c, 0.0)
        box(sn + f"_plank{i}", (1.0, 0.45, 0.05), (O.x + 1.6 + 1.0 * i, O.y + 3.3, 1.2 * (i % 3) + 1.2), M_wood("bs_plank", (0.75, 0.55, 0.3), (0.6, 0.42, 0.22)), c, 0.01)
    brick = [M(f"bs_brick{k}", cc_, 0.6) for k, cc_ in enumerate([(0.9, 0.25, 0.2), (0.2, 0.5, 0.95), (0.25, 0.75, 0.3), (1.0, 0.8, 0.15)])]
    for r_ in range(4):
        for k in range(7):
            box(sn + f"_wall{r_}_{k}", (0.42, 0.3, 0.24), (O.x + 1.7 + 0.44 * k + 0.22 * (r_ % 2), O.y + 4.1, 0.12 + 0.25 * r_), brick[(k + r_) % 4], c, 0.02)
    # traffic cones, striped barrier, brick piles, wheelbarrow
    org = M("bs_cone", (1.0, 0.4, 0.05), 0.5); wht = M("bs_white", (0.96, 0.96, 0.96), 0.5)
    for i, x in enumerate((-4.2, -3.4, 3.4, 4.2)):
        _cone(sn + f"_tcone{i}", 0.16, 0.02, 0.5, (O.x + x, O.y - 1.6, 0.25), org, c); cyl(sn + f"_tcb{i}", 0.17, 0.03, (O.x + x, O.y - 1.6, 0.015), org, c, 20)
        cyl(sn + f"_tcs{i}", 0.125, 0.06, (O.x + x, O.y - 1.6, 0.28), wht, c, 20)
    for k in range(6): box(sn + f"_bar{k}", (0.5, 0.06, 0.2), (O.x - 1.25 + 0.5 * k, O.y + 2.2, 0.75), [org, wht][k % 2], c, 0.01)
    for sx in (-1.5, 1.5): box(sn + f"_barleg{sx}", (0.06, 0.06, 0.8), (O.x + sx, O.y + 2.2, 0.4), steel, c, 0.0)
    for k in range(10): box(sn + f"_pile{k}", (0.42, 0.3, 0.24), (O.x - 3.0 + 0.44 * (k % 4), O.y + 0.8, 0.12 + 0.25 * (k // 4)), brick[k % 4], c, 0.02)
    wb = _empty(sn + "_barrow", (O.x + 3.4, O.y + 0.2, 0.0), c)
    box(sn + "_wbtub", (0.7, 0.45, 0.25), (0, 0, 0.42), M("bs_green", (0.2, 0.6, 0.3), 0.5), c, 0.06).parent = wb
    cyl(sn + "_wbwheel", 0.16, 0.08, (0.42, 0, 0.16), blk, c, 20, rot=(math.radians(90), 0, 0)).parent = wb
    # house board (front right): where the song's toy house gets built
    HX, HY = O.x + 2.5, O.y - 0.3
    box(sn + "_board", (1.5, 1.2, 0.08), (HX, HY, 0.04), M_wood("bs_board", (0.7, 0.5, 0.3), (0.55, 0.38, 0.2)), c, 0.01)
    # signs: safety helmet sign
    box(sn + "_sign", (1.1, 0.05, 0.7), (O.x - 1.0, O.y + 4.6, 1.9), yel, c, 0.02)
    sets2.text(sn + "_signt", "BUILD!", (O.x - 1.0, O.y + 4.56, 1.9), 0.3, blk, c)
    _sun(sn, O, c); _fills(sn, O, c)
    SETS[sn] = dict(origin=O, coll=c, crane=jib, hook=hook, house=(HX, HY), bricks=brick, barrow=wb,
                    cams=_cams("build_wide", O, {"insert:house": ((HX - 0.2, HY - 2.6, 1.2), (HX, HY, 0.45), 32),
                                                 "insert:crane": ((O.x - 0.5, O.y - 3.0, 1.5), (CX + 1.5, CY, 4.0), 28)}))
    return SETS[sn]

# 2 ---------------------------------------------------------------- SUNFLOWER MAZE: tall sunflower rows, straw bales, windmill
def _sunflower(sn, i, loc, c, h, rnd):
    e = _empty(sn + f"_sf{i}", loc, c); st = M("sf_stem", (0.25, 0.55, 0.18), 0.8)
    cyl(sn + f"_sfs{i}", 0.03, h, (0, 0, h / 2), st, c, 8).parent = e
    hd = _empty(sn + f"_sfh{i}", (0, -0.04, h), c); hd.parent = e; hd.rotation_euler = (math.radians(rnd.uniform(70, 95)), 0, math.radians(rnd.uniform(-15, 15)))
    cyl(sn + f"_sfc{i}", 0.13, 0.04, (0, 0, 0), M("sf_core", (0.32, 0.2, 0.08), 0.9, bump=1.0, bump_scale=120), c, 20).parent = hd
    _torus(sn + f"_sfp{i}", 0.2, 0.08, (0, 0, 0), M("sf_petal", (1.0, 0.78, 0.05), 0.5), c).parent = hd
    for k in range(2):
        lf = sph(sn + f"_sfl{i}_{k}", 0.12, (0.1 * (1 - 2 * k), 0, h * (0.35 + 0.2 * k)), M("sf_leaf", (0.3, 0.6, 0.2), 0.7), c, seg=10, scale=(1.6, 0.3, 0.7)); lf.parent = e
    return e
def build_sunflower(O=Vector((13400, 0, 0))):
    sn = "sunflower"; c = col(sn); rnd = random.Random(103)
    cyl(sn + "_ground", 70, 0.2, (O.x, O.y + 8, -0.1), M("sf_soil", (0.55, 0.62, 0.28), 0.95, bump=0.8, bump_scale=30), c, 96, bevel=0)
    cyl(sn + "_path", 5.0, 0.02, (O.x, O.y - 0.6, 0.0), M("sf_path", (0.8, 0.68, 0.45), 0.95, bump=0.8, bump_scale=50), c, 64, bevel=0)
    _sky(sn, O, c, (0.35, 0.6, 1.0), (1.0, 0.92, 0.75), 2.8); _clouds(sn, O, c, rnd, 6)
    sph(sn + "_sunball", 4.5, (O.x - 24, O.y + 110, 40.0), M("sf_sun", (1, 1, 0.85), 0.5, emit=(1.0, 0.9, 0.6), emit_str=14.0), c)
    flowers = []; i = 0
    for row, (y0, n, h0) in enumerate([(1.2, 14, 1.9), (2.0, 16, 2.1), (2.9, 18, 2.3), (4.0, 22, 2.4)]):
        for k in range(n):
            x = -5.0 + 10.0 * k / (n - 1) + rnd.uniform(-0.15, 0.15)
            if row == 0 and abs(x) < 0.7: continue       # gap in the front row: the maze entrance
            flowers.append(_sunflower(sn, i, (O.x + x, O.y + y0 + rnd.uniform(-0.15, 0.15), 0), c, h0 + rnd.uniform(-0.2, 0.25), rnd)); i += 1
    for sx in (-1, 1):                                  # side walls of the maze
        for k in range(6): flowers.append(_sunflower(sn, i, (O.x + 4.2 * sx + rnd.uniform(-0.1, 0.1), O.y - 1.8 + 0.55 * k, 0), c, 1.9 + rnd.uniform(-0.1, 0.2), rnd)); i += 1
    hay = M("sf_hay", (0.92, 0.78, 0.38), 0.95, bump=0.8, bump_scale=80)
    bales = [box(sn + f"_hay{k}", (0.9, 0.55, 0.5), (O.x + x, O.y + y, 0.25), hay, c, 0.06) for k, (x, y) in enumerate([(-3.0, 0.3), (3.0, 0.5), (-2.4, 0.5)])]
    # windmill far back
    wm = _empty(sn + "_windmill", (O.x + 9, O.y + 16, 0), c)
    _cone(sn + "_wmt", 1.2, 0.7, 5.0, (0, 0, 2.5), M("sf_wmt", (0.95, 0.92, 0.85), 0.6), c, 16).parent = wm
    bl = _empty(sn + "_blades", (O.x + 9, O.y + 14.8, 4.6), c)
    for k in range(4):
        b = box(sn + f"_blade{k}", (0.3, 0.05, 2.2), (0, 0, 1.15), M("sf_blade", (0.75, 0.3, 0.2), 0.6), c, 0.01); p = _empty(sn + f"_bp{k}", (0, 0, 0), c); p.parent = bl; b.parent = p; p.rotation_euler = (0, math.radians(90 * k), 0)
    # wooden arch sign at the entrance
    wood = M_wood("sf_wood", (0.6, 0.4, 0.22), (0.45, 0.3, 0.15))
    for sx in (-0.75, 0.75): box(sn + f"_post{sx}", (0.12, 0.12, 2.2), (O.x + sx, O.y + 1.1, 1.1), wood, c, 0.01)
    box(sn + "_archb", (1.8, 0.1, 0.42), (O.x, O.y + 1.05, 2.3), wood, c, 0.02)
    sets2.text(sn + "_archt", "MAZE", (O.x, O.y + 0.99, 2.3), 0.3, M("sf_txt", (1, 0.95, 0.8), 0.5), c)
    _sun(sn, O, c, 4.8, (1.0, 0.92, 0.75), 50, 20); _fills(sn, O, c, frontc=(1.0, 0.93, 0.82))
    SETS[sn] = dict(origin=O, coll=c, flowers=flowers, bales=bales, blades=bl,
                    cams=_cams("sun_wide", O, {"insert:maze": ((O.x, O.y - 2.2, 1.3), (O.x, O.y + 2.0, 1.2), 24),
                                               "insert:flowers": ((O.x - 2.5, O.y - 1.2, 1.5), (O.x - 2.0, O.y + 2.0, 2.0), 30)}))
    return SETS[sn]

# 3 ---------------------------------------------------------------- CIRCUS BIG TOP: striped tent inside, sawdust ring, bunting
def build_circus(O=Vector((13800, 0, 0))):
    sn = "circus"; c = col(sn); rnd = random.Random(104)
    red = M("cc_red", (0.85, 0.1, 0.12), 0.6); wht = M("cc_white", (0.98, 0.95, 0.9), 0.6); gold = M("cc_gold", (1.0, 0.78, 0.2), 0.3, metal=0.6)
    cyl(sn + "_floor", 30, 0.2, (O.x, O.y + 3, -0.1), M("cc_floor", (0.35, 0.18, 0.1), 0.9), c, 64, bevel=0)
    cyl(sn + "_ring", 5.2, 0.04, (O.x, O.y + 0.8, 0.0), M("cc_saw", (0.88, 0.7, 0.45), 0.95, bump=1.0, bump_scale=80), c, 64, bevel=0)
    _torus(sn + "_ringedge", 5.2, 0.14, (O.x, O.y + 0.8, 0.12), red, c)
    # striped tent wall (cylinder segments) + roof cone
    R = 11.0
    for k in range(48):
        a = 2 * math.pi * k / 48; x, y = R * math.cos(a), R * math.sin(a) + 2.0
        box(sn + f"_wall{k}", (1.45, 0.1, 8.0), (O.x + x, O.y + y, 4.0), [red, wht][k % 2], c, 0, rot=(0, 0, a + math.pi / 2))
    _cone(sn + "_roof", R + 0.2, 0.3, 6.0, (O.x, O.y + 2.0, 11.0), M("cc_roof", (0.95, 0.88, 0.8), 0.7, emit=(0.6, 0.4, 0.3), emit_str=0.25), c, 48)
    cyl(sn + "_pole", 0.15, 14.0, (O.x, O.y + 5.0, 7.0), gold, c, 16)
    # bunting strands from the pole
    fl = [M(f"cc_flag{k}", cc_, 0.5) for k, cc_ in enumerate([(1, 0.85, 0.15), (0.2, 0.55, 1.0), (0.2, 0.8, 0.35), (0.95, 0.3, 0.8)])]
    for s_ in range(6):
        a = math.radians(-160 + s_ * 28)
        for k in range(10):
            t = (k + 0.5) / 10; x, y = (R - 1) * t * math.cos(a), (R - 1) * t * math.sin(a) + 5.0; z = 12.0 - 6.5 * t - 1.0 * math.sin(t * math.pi)
            _cone(sn + f"_bt{s_}_{k}", 0.18, 0.0, 0.3, (O.x + x, O.y + y, z - 0.18), fl[(s_ + k) % 4], c, 3, rot=(math.radians(180), 0, a))
    # stands (tiered benches) behind, with spot lights
    for tier in range(4):
        for k in range(18):
            a = math.radians(30 + 120 * k / 17); r_ = 7.0 + tier * 0.9
            b = box(sn + f"_bench{tier}_{k}", (1.2, 0.6, 0.45 + tier * 0.45), (O.x - r_ * math.cos(a), O.y + 2.0 + r_ * math.sin(a), (0.45 + tier * 0.45) / 2), M(f"cc_bench{tier % 2}", [(0.2, 0.25, 0.6), (0.3, 0.35, 0.75)][tier % 2], 0.6), c, 0.03, rot=(0, 0, -a + math.pi / 2))
    # circus props: drums/podiums + star balls
    pods = []
    for k, (x, y, cc_) in enumerate([(-3.0, 1.8, (0.2, 0.55, 1.0)), (3.0, 1.8, (1, 0.8, 0.15)), (-3.8, 0.0, (0.9, 0.2, 0.3)), (3.8, 0.0, (0.3, 0.8, 0.4))]):
        p = cyl(sn + f"_pod{k}", 0.45, 0.55, (O.x + x, O.y + y, 0.28), M(f"cc_pod{k}", cc_, 0.4, coat=0.4), c, 32); pods.append(p)
        _torus(sn + f"_podr{k}", 0.45, 0.04, (O.x + x, O.y + y, 0.55), gold, c)
    balls = [sph(sn + f"_ball{k}", 0.3, (O.x + x, O.y + 2.6, 0.3), M(f"cc_ball{k}", cc_, 0.3, coat=0.8), c, seg=24)
             for k, (x, cc_) in enumerate([(-1.6, (1, 0.3, 0.3)), (1.6, (0.3, 0.5, 1.0))])]
    # lights: warm spots + coloured rim
    for k, (x, cc_) in enumerate([(-3, (1, 0.6, 0.5)), (0, (1, 0.95, 0.8)), (3, (0.6, 0.7, 1))]):
        sp = bpy.data.objects.new(sn + f"_spot{k}", bpy.data.lights.new(sn + f"_spot{k}", "SPOT")); c.objects.link(sp)
        sp.data.energy = 2500; sp.data.color = cc_; sp.data.spot_size = math.radians(45); sp.location = (O.x + x, O.y - 3.5, 7.0)
        d = Vector((O.x + x * 0.3, O.y + 0.5, 0)) - sp.location; sp.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    area(sn + "_top", (O.x, O.y + 1, 9.0), (O.x, O.y + 1, 0), 900, 10.0, c, (1.0, 0.9, 0.75))
    _fills(sn, O, c, 300, 300, (1.0, 0.8, 0.7), (1.0, 0.92, 0.85))
    w = bpy.data.worlds.get("world")
    SETS[sn] = dict(origin=O, coll=c, pods=pods, balls=balls,
                    cams=_cams("circus_wide", O, {"insert:ring": ((O.x + 2.0, O.y - 3.0, 1.2), (O.x - 0.5, O.y + 2.0, 0.6), 26),
                                                  "insert:top": ((O.x, O.y - 3.0, 1.2), (O.x, O.y + 5.0, 6.0), 22)}))
    return SETS[sn]

# 4 ---------------------------------------------------------------- CLOUD LAND: pastel clouds to stand on, rainbow arch, floating islands
def build_cloudland(O=Vector((14200, 0, 0))):
    sn = "cloudland"; c = col(sn); rnd = random.Random(106)
    cl = M("cl_cloud", (1.0, 0.98, 1.0), 0.9, emit=(1.0, 0.95, 1.0), emit_str=0.35)
    pinkc = M("cl_pink", (1.0, 0.82, 0.92), 0.9, emit=(1.0, 0.8, 0.9), emit_str=0.3)
    cyl(sn + "_floor", 9.0, 0.3, (O.x, O.y + 1.0, -0.15), cl, c, 64, bevel=0)
    for k in range(70):                                  # fluffy cloud floor lumps + back wall of clouds
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(4.5, 9.0); x, y = r * math.cos(a), r * math.sin(a) * 0.9 + 1.0
        if y < -1.0 and abs(x) < 3.5: continue
        sph(sn + f"_lump{k}", rnd.uniform(0.5, 1.2), (O.x + x, O.y + y, rnd.uniform(-0.2, 0.3)), [cl, pinkc][k % 3 == 0], c, seg=14, scale=(1.3, 1, 0.7))
    _sky(sn, O, c, (0.55, 0.6, 1.0), (1.0, 0.82, 0.9), 2.4)
    _clouds(sn, O, c, rnd, 14, pinkc, (4, 30))
    rb = [(1, 0.25, 0.3), (1, 0.6, 0.2), (1, 0.9, 0.25), (0.35, 0.85, 0.4), (0.3, 0.6, 1.0), (0.6, 0.4, 0.95)]
    bands = []
    for k, cc_ in enumerate(rb):
        t = _torus(sn + f"_rain{k}", 7.6 - 0.32 * k, 0.16, (O.x, O.y + 6.0, 0.2), M(f"cl_rb{k}", cc_, 0.4, emit=cc_, emit_str=1.6), c, rot=(math.radians(90), 0, 0)); bands.append(t)
    for sx in (-1, 1): sph(sn + f"_rbcloud{sx}", 1.4, (O.x + 6.6 * sx, O.y + 6.0, 0.4), cl, c, seg=18, scale=(1.5, 1, 0.8))
    isles = []
    for k, (x, y, z) in enumerate([(-5.5, 9, 4.5), (5.5, 10, 5.5), (0, 14, 8.0)]):
        e = _empty(sn + f"_isle{k}", (O.x + x, O.y + y, z), c)
        _cone(sn + f"_isb{k}", 1.0, 0.1, 1.2, (0, 0, -0.6), M("cl_rock", (0.75, 0.6, 0.55), 0.9), c, 16, rot=(math.radians(180), 0, 0)).parent = e
        cyl(sn + f"_ist{k}", 1.0, 0.15, (0, 0, 0.05), M("cl_grass", (0.55, 0.85, 0.5), 0.8), c, 24).parent = e
        sph(sn + f"_istree{k}", 0.45, (0, 0, 0.6), M("cl_tree", (0.6, 0.9, 0.7), 0.8), c, seg=14).parent = e
        isles.append(e)
    stars = [sph(sn + f"_star{k}", 0.08, (O.x + rnd.uniform(-6, 6), O.y + rnd.uniform(2, 10), rnd.uniform(2.5, 6)), M("cl_star", (1, 1, 0.8), 0.3, emit=(1, 0.95, 0.7), emit_str=6), c, seg=8) for k in range(30)]
    _sun(sn, O, c, 3.5, (1.0, 0.9, 0.95), 50, 10); _fills(sn, O, c, 700, 400, (0.9, 0.85, 1.0), (1.0, 0.9, 0.95))
    SETS[sn] = dict(origin=O, coll=c, rainbow=bands, isles=isles, stars=stars,
                    cams=_cams("cloud_wide", O, {"insert:rainbow": ((O.x, O.y - 3.0, 1.2), (O.x, O.y + 6.0, 3.0), 22)}))
    return SETS[sn]

# 5 ---------------------------------------------------------------- ICE LAKE: frozen lake, igloo, snowy pines, aurora night sky
def build_icelake(O=Vector((14600, 0, 0))):
    sn = "icelake"; c = col(sn); rnd = random.Random(107)
    snow = M("il_snow", (0.95, 0.97, 1.0), 0.75, bump=0.5, bump_scale=30, emit=(0.5, 0.55, 0.7), emit_str=0.12)
    cyl(sn + "_ground", 70, 0.2, (O.x, O.y + 8, -0.1), snow, c, 96, bevel=0)
    ice = M("il_ice", (0.6, 0.82, 0.95), 0.08, coat=1.0, emit=(0.3, 0.45, 0.7), emit_str=0.25)
    cyl(sn + "_lake", 7.0, 0.02, (O.x, O.y + 8.5, 0.01), ice, c, 64, bevel=0)
    skym = sets2.M_sky_window(sn + "_skym", top=(0.05, 0.08, 0.25), bottom=(0.25, 0.3, 0.6), strength=1.6, trees=False)
    plane(sn + "_sky", (400, 160), (O.x, O.y + 120, 40), skym, c, rot=(math.radians(90), 0, 0))
    for sx in (-1, 1): plane(sn + f"_sky{sx}", (300, 160), (O.x + 120 * sx, O.y + 30, 40), skym, c, rot=(math.radians(90), 0, math.radians(90)))
    aur = []
    for k, cc_ in enumerate([(0.2, 1.0, 0.6), (0.3, 0.8, 1.0), (0.8, 0.4, 1.0)]):
        vs, fs = [], []
        for j in range(61):
            t = j / 60; x = -70 + 140 * t; y = 6 * math.sin(t * 7 + k * 1.3); z = 6 * math.sin(t * 4.5 + k) + 3 * k
            vs += [(x, y, z), (x, y + 1.5, z + 14 + 3 * math.sin(t * 9 + k))]
            if j: fs.append((2 * j - 2, 2 * j - 1, 2 * j + 1, 2 * j))
        me = bpy.data.meshes.new(sn + f"_aurora{k}"); me.from_pydata(vs, [], fs)
        p = bpy.data.objects.new(sn + f"_aurora{k}", me); c.objects.link(p); p.location = (O.x - 5 + 8 * k, O.y + 95 - 4 * k, 26)
        p.data.materials.append(M(f"il_aur{k}", cc_, 0.5, emit=cc_, emit_str=2.5, alpha=0.45)); aur.append(p)
    stars = [sph(sn + f"_star{k}", rnd.uniform(0.12, 0.3), (O.x + rnd.uniform(-90, 90), O.y + 110, rnd.uniform(10, 70)), M("il_star", (1, 1, 1), 0.3, emit=(1, 1, 1), emit_str=8), c, seg=6) for k in range(80)]
    sph(sn + "_moon", 4.0, (O.x + 35, O.y + 110, 50), M("il_moon", (1, 1, 0.92), 0.5, emit=(1, 0.98, 0.9), emit_str=6), c, seg=24)
    # snowy pines
    pine = M("il_pine", (0.1, 0.35, 0.25), 0.8); cap = snow; trunk = M("il_trunk", (0.35, 0.22, 0.12), 0.9)
    pines = []
    for k in range(22):
        x = rnd.uniform(-12, 12); y = rnd.uniform(4, 16)
        if abs(x) < 7 and 3.0 < y < 14: x = 8.5 * (1 if x > 0 else -1) + rnd.uniform(-1, 2) * (1 if x > 0 else -1)
        h = rnd.uniform(2.2, 4.0); e = _empty(sn + f"_pine{k}", (O.x + x, O.y + y, 0), c)
        cyl(sn + f"_ptr{k}", 0.12, 0.6, (0, 0, 0.3), trunk, c, 8).parent = e
        for j in range(3):
            _cone(sn + f"_pc{k}_{j}", h * (0.36 - 0.09 * j), 0.0, h * 0.45, (0, 0, 0.5 + h * (0.18 + 0.22 * j)), pine, c, 12).parent = e
            _cone(sn + f"_ps{k}_{j}", h * (0.2 - 0.05 * j), 0.0, h * 0.2, (0, 0, 0.5 + h * (0.31 + 0.22 * j)), cap, c, 12).parent = e
        pines.append(e)
    # igloo (left) + snowman (right) + sled
    iglo = M("il_igloo", (0.92, 0.95, 1.0), 0.6, bump=0.6, bump_scale=10)
    sph(sn + "_igloo", 1.4, (O.x - 3.6, O.y + 2.8, 0.0), iglo, c, seg=32, scale=(1, 1, 0.85))
    cyl(sn + "_iglodoor", 0.45, 0.9, (O.x - 3.4, O.y + 1.5, 0.35), iglo, c, 24, rot=(math.radians(90), 0, math.radians(15)))
    sph(sn + "_iglodark", 0.35, (O.x - 3.3, O.y + 1.05, 0.38), M("il_dark", (0.05, 0.06, 0.1), 0.9, emit=(1.0, 0.6, 0.3), emit_str=1.5), c, seg=16, scale=(1, 0.3, 1))
    sm = _empty(sn + "_snowman", (O.x + 3.6, O.y + 1.8, 0), c)
    for j, (r, z) in enumerate([(0.5, 0.45), (0.36, 1.15), (0.25, 1.65)]): sph(sn + f"_sm{j}", r, (0, 0, z), snow, c, seg=20).parent = sm
    _cone(sn + "_smnose", 0.05, 0.0, 0.25, (0, -0.3, 1.65), M("il_carrot", (1, 0.5, 0.1), 0.5), c, 12, rot=(math.radians(90), 0, 0)).parent = sm
    cyl(sn + "_smhat", 0.2, 0.3, (0, 0, 1.98), M("il_hat", (0.1, 0.1, 0.15), 0.5), c, 20).parent = sm
    box(sn + "_sled", (0.5, 1.0, 0.08), (O.x + 2.6, O.y + 0.2, 0.15), M("il_sled", (0.85, 0.15, 0.15), 0.4, coat=0.5), c, 0.03)
    # lights: cool moonlight + warm igloo glow
    _sun(sn, O, c, 1.6, (0.7, 0.8, 1.0), 55, 30)
    sets2.point(sn + "_iglight", (O.x - 3.3, O.y + 1.2, 0.5), 150, c, (1.0, 0.6, 0.3), 0.2)
    _fills(sn, O, c, 700, 450, (0.6, 0.7, 1.0), (0.85, 0.9, 1.0))
    SETS[sn] = dict(origin=O, coll=c, aurora=aur, stars=stars, pines=pines, snowman=sm,
                    cams=_cams("ice_wide", O, {"insert:lake": ((O.x, O.y - 2.5, 1.6), (O.x, O.y + 8.0, 0.8), 26),
                                               "insert:sky": ((O.x, O.y - 2.0, 1.2), (O.x, O.y + 40, 10), 20)}))
    return SETS[sn]

# 6 ---------------------------------------------------------------- DUCK POND: meadow pond, reeds, lily pads, jetty, little duck house
def build_duckpond(O=Vector((15000, 0, 0))):
    sn = "duckpond"; c = col(sn); rnd = random.Random(109)
    cyl(sn + "_ground", 70, 0.2, (O.x, O.y + 8, -0.1), M("dp_grass", (0.38, 0.68, 0.25), 0.9, bump=0.8, bump_scale=22), c, 96, bevel=0)
    PX, PY = O.x, O.y + 3.6
    water = M("dp_water", (0.2, 0.55, 0.75), 0.05, coat=1.0, emit=(0.1, 0.3, 0.45), emit_str=0.2)
    cyl(sn + "_pondrim", 3.9, 0.04, (PX, PY, 0.0), M("dp_mud", (0.5, 0.4, 0.25), 0.9), c, 64, bevel=0)
    pond = cyl(sn + "_pond", 3.6, 0.04, (PX, PY, 0.02), water, c, 64, bevel=0); pond.scale = (1.5, 0.8, 1)
    pond.parent = None
    lily = M("dp_lily", (0.25, 0.6, 0.25), 0.6); lf = M("dp_lotus", (1.0, 0.6, 0.8), 0.5)
    pads = []
    for k in range(12):
        x, y = rnd.uniform(-4.5, 4.5), rnd.uniform(-1.8, 1.8)
        if (x / 5.2) ** 2 + (y / 2.6) ** 2 > 1: continue
        pads.append(cyl(sn + f"_pad{k}", rnd.uniform(0.15, 0.28), 0.01, (PX + x, PY + y, 0.05), lily, c, 20))
        if k % 3 == 0: sph(sn + f"_lotus{k}", 0.07, (PX + x, PY + y, 0.1), lf, c, seg=10, scale=(1, 1, 0.7))
    reed = M("dp_reed", (0.35, 0.55, 0.2), 0.8); cat = M("dp_cat", (0.45, 0.28, 0.12), 0.9)
    reeds = []
    for k in range(40):
        a = rnd.uniform(0.15 * math.pi, 0.85 * math.pi); x, y = 5.6 * math.cos(a) * 1.02, 2.9 * math.sin(a) + 0.1
        h = rnd.uniform(0.7, 1.3); r_ = cyl(sn + f"_reed{k}", 0.015, h, (PX + x, PY + y, h / 2), reed, c, 6); reeds.append(r_)
        if k % 2 == 0: cyl(sn + f"_cat{k}", 0.035, 0.16, (PX + x, PY + y, h), cat, c, 8)
    # wooden jetty (right) + duck house on stilts (left)
    wood = M_wood("dp_wood", (0.62, 0.42, 0.24), (0.48, 0.32, 0.16))
    box(sn + "_jetty", (0.9, 2.4, 0.08), (PX + 3.2, PY - 1.2, 0.25), wood, c, 0.01)
    for sx in (-0.4, 0.4):
        for sy in (-2.2, -0.2): cyl(sn + f"_jleg{sx}{sy}", 0.05, 0.5, (PX + 3.2 + sx, PY + sy, 0.1), wood, c, 8)
    DH = _empty(sn + "_duckhouse", (PX - 3.6, PY - 1.6, 0), c)
    for sx in (-0.3, 0.3): cyl(sn + f"_dhleg{sx}", 0.04, 0.5, (sx, 0, 0.25), wood, c, 8).parent = DH
    box(sn + "_dhbox", (0.8, 0.7, 0.55), (0, 0, 0.78), M("dp_dh", (0.95, 0.85, 0.5), 0.6), c, 0.03).parent = DH
    _cone(sn + "_dhroof", 0.65, 0.0, 0.4, (0, 0, 1.25), M("dp_roof", (0.85, 0.25, 0.2), 0.5), c, 4, rot=(0, 0, math.radians(45))).parent = DH
    sph(sn + "_dhdoor", 0.16, (0, -0.35, 0.72), M("dp_dark", (0.1, 0.06, 0.04), 0.9), c, seg=12, scale=(1, 0.2, 1.2)).parent = DH
    trees = [sets_park.tree(sn + f"_tree{i}", (O.x + x, O.y + y, 0), c, h, r, i, seed=i + 190) for i, (x, y, h, r) in enumerate([(-7.0, 7.5, 4.0, 1.7), (7.5, 8.0, 3.8, 1.5), (-9.0, 2.5, 3.4, 1.2)])]
    fcol = [(1, 0.3, 0.4), (1, 0.85, 0.2), (1, 1, 1), (0.6, 0.5, 1.0)]
    for i in range(90):
        x, y = rnd.uniform(-8, 8), rnd.uniform(-2.5, 9)
        if (x / 6.2) ** 2 + ((y - 3.6) / 3.3) ** 2 < 1 or (abs(x) < 2.5 and y < 0.5): continue
        sph(sn + f"_fl{i}", 0.04, (O.x + x, O.y + y, 0.12), M(f"dp_fl{i % 4}", fcol[i % 4], 0.5), c, seg=8, scale=(1, 1, 0.6))
    _sky(sn, O, c, (0.35, 0.62, 1.0), (0.92, 0.96, 1.0)); _clouds(sn, O, c, rnd)
    sph(sn + "_sunball", 4.0, (O.x - 30, O.y + 110, 46.0), M("dp_sun", (1, 1, 0.9), 0.5, emit=(1.0, 0.95, 0.8), emit_str=14.0), c)
    _sun(sn, O, c); _fills(sn, O, c)
    SETS[sn] = dict(origin=O, coll=c, pond=(PX, PY), pads=pads, reeds=reeds, duckhouse=DH,
                    cams=_cams("pond_wide", O, {"insert:pond": ((O.x, O.y - 1.6, 1.5), (PX, PY, 0.1), 26),
                                                "insert:house": ((PX - 2.6, PY - 4.0, 1.0), (PX - 3.6, PY - 1.6, 0.7), 30)}))
    return SETS[sn]

# 7 ---------------------------------------------------------------- ROBOT FACTORY: bright toy factory, conveyor belt, toy box, lights
def build_robotfactory(O=Vector((15400, 0, 0))):
    sn = "robotfactory"; c = col(sn); rnd = random.Random(112)
    floor = sets2.M_tiles("rf_floor", (0.85, 0.88, 0.95), (0.7, 0.75, 0.85), (0.5, 0.55, 0.65), 3.0, 0.3)
    wall = M("rf_wall", (0.55, 0.75, 0.95), 0.7); ceil = M("rf_ceil", (0.9, 0.92, 0.98), 0.8)
    sets2.room(sn, O, 14, 10, 5, wall, floor, ceil, c)
    steel = M("rf_steel", (0.65, 0.68, 0.72), 0.3, metal=0.9); blk = M("rf_belt", (0.12, 0.12, 0.14), 0.6)
    ora = M("rf_orange", (1.0, 0.5, 0.1), 0.4, coat=0.4); glow = [M(f"rf_glow{k}", cc_, 0.3, emit=cc_, emit_str=3.0) for k, cc_ in enumerate([(0.2, 1, 0.5), (1, 0.3, 0.3), (0.3, 0.6, 1.0), (1, 0.85, 0.2)])]
    # conveyor belt along the back, running right to left into the big toy box
    BY = O.y + 2.2
    box(sn + "_belt", (8.0, 0.8, 0.08), (O.x + 0.5, BY, 0.75), blk, c, 0.01)
    box(sn + "_beltside", (8.0, 0.9, 0.5), (O.x + 0.5, BY, 0.45), ora, c, 0.03)
    rollers = []
    for k in range(16): rollers.append(cyl(sn + f"_roll{k}", 0.06, 0.82, (O.x - 3.3 + 0.5 * k, BY - 0.46, 0.75), steel, c, 12, rot=(math.radians(90), 0, 0)))
    TB = (O.x - 4.6, BY - 0.1)
    box(sn + "_toybox", (1.4, 1.1, 0.9), (TB[0], TB[1], 0.45), M("rf_box", (0.95, 0.3, 0.45), 0.5, coat=0.3), c, 0.05)
    lid = _empty(sn + "_lidp", (TB[0], TB[1] + 0.55, 0.9), c)
    box(sn + "_lid", (1.45, 1.15, 0.08), (0, -0.55, 0.04), M("rf_lid", (1.0, 0.8, 0.2), 0.5), c, 0.03).parent = lid
    sets2.text(sn + "_boxt", "TOYS", (TB[0], TB[1] - 0.56, 0.5), 0.28, M("rf_txt", (1, 1, 1), 0.4), c)
    # robot arms over the belt
    arms = []
    for k, x in enumerate((-1.5, 2.5)):
        e = _empty(sn + f"_arm{k}", (O.x + x, BY + 0.9, 0.0), c)
        cyl(sn + f"_armb{k}", 0.3, 0.4, (0, 0, 0.2), ora, c, 20).parent = e
        up = _empty(sn + f"_armu{k}", (0, 0, 0.4), c); up.parent = e
        box(sn + f"_arm1{k}", (0.18, 0.18, 1.4), (0, 0, 0.7), ora, c, 0.03).parent = up
        box(sn + f"_arm2{k}", (0.16, 1.0, 0.16), (0, -0.5, 1.4), ora, c, 0.03).parent = up
        sph(sn + f"_armh{k}", 0.13, (0, -1.0, 1.3), steel, c, seg=14).parent = up
        arms.append(up)
    # toys waiting on the belt (they ride into the box)
    toys = []
    tc_ = [(1, 0.3, 0.3), (0.3, 0.6, 1.0), (0.3, 0.8, 0.35), (1, 0.8, 0.2), (0.8, 0.45, 1.0)]
    for k in range(8):
        x = O.x + 3.8 - 0.9 * k
        if k % 3 == 0: o = box(sn + f"_toy{k}", (0.3, 0.3, 0.3), (x, BY, 0.94), M(f"rf_toy{k % 5}", tc_[k % 5], 0.4, coat=0.5), c, 0.04)
        elif k % 3 == 1: o = sph(sn + f"_toy{k}", 0.17, (x, BY, 0.96), M(f"rf_toy{k % 5}", tc_[k % 5], 0.4, coat=0.5), c, seg=18)
        else: o = _cone(sn + f"_toy{k}", 0.16, 0.0, 0.34, (x, BY, 0.96), M(f"rf_toy{k % 5}", tc_[k % 5], 0.4, coat=0.5), c, 16)
        toys.append(o)
    # control panel + blinking lights + pipes, gears on the wall
    box(sn + "_panel", (1.2, 0.5, 1.1), (O.x + 4.6, O.y + 0.6, 0.55), steel, c, 0.04)
    lamps = []
    for k in range(6): lamps.append(sph(sn + f"_lamp{k}", 0.06, (O.x + 4.2 + 0.16 * k, O.y + 0.34, 1.0), glow[k % 4], c, seg=10))
    gears = []
    for k, (x, z, r) in enumerate([(-2.5, 3.2, 0.7), (-1.3, 3.8, 0.45), (3.5, 3.3, 0.8), (1.8, 3.9, 0.5)]):
        g = _torus(sn + f"_gear{k}", r, r * 0.2, (O.x + x, O.y + 4.9, z), M(f"rf_gear{k % 2}", [(1, 0.8, 0.2), (0.3, 0.8, 0.9)][k % 2], 0.4, metal=0.5), c, rot=(math.radians(90), 0, 0)); gears.append(g)
    for k in range(3): cyl(sn + f"_pipe{k}", 0.1, 14.0, (O.x, O.y + 4.8, 4.2 + 0.25 * k), [steel, ora, steel][k], c, 16, rot=(0, math.radians(90), 0))
    for k, x in enumerate((-4.0, 0.0, 4.0)):
        area(sn + f"_ceil{k}", (O.x + x, O.y + 1.0, 4.8), (O.x + x, O.y + 1.0, 0), 350, 2.5, c, (0.95, 0.97, 1.0))
    _fills(sn, O, c, 350, 350, (0.85, 0.9, 1.0), (1.0, 0.97, 0.95))
    SETS[sn] = dict(origin=O, coll=c, toys=toys, toybox=TB, lid=lid, arms=arms, lamps=lamps, glow=glow, gears=gears, rollers=rollers, belty=BY,
                    cams=_cams("factory_wide", O, {"insert:belt": ((O.x + 1.0, O.y - 1.6, 1.6), (O.x, BY, 0.9), 26),
                                                   "insert:toybox": ((TB[0] + 1.6, TB[1] - 2.8, 1.5), (TB[0], TB[1], 0.7), 30)}))
    return SETS[sn]

# 8 ---------------------------------------------------------------- TOWN SQUARE: helpers' town - clinic, bakery, bus stop, fountain
def _shop(sn, k, x, y, w, h, wallc, roofc, c, label, awning):
    e = _empty(sn + f"_shop{k}", (x, y, 0), c)
    box(sn + f"_sw{k}", (w, 1.6, h), (0, 0.8, h / 2), M(f"ts_wall{k}", wallc, 0.7), c, 0.03).parent = e
    _cone(sn + f"_sr{k}", w * 0.8, 0.0, 1.0, (0, 0.8, h + 0.5), M(f"ts_roof{k}", roofc, 0.6), c, 4, rot=(0, 0, math.radians(45))).parent = e
    box(sn + f"_sd{k}", (0.6, 0.05, 1.2), (-w * 0.2, -0.01, 0.6), M("ts_door", (0.45, 0.28, 0.15), 0.6), c, 0.02).parent = e
    box(sn + f"_swin{k}", (0.7, 0.05, 0.6), (w * 0.22, -0.01, 1.2), M("ts_win", (0.9, 0.95, 1.0), 0.1, emit=(1.0, 0.9, 0.7), emit_str=0.8), c, 0.02).parent = e
    for j in range(6):
        a = box(sn + f"_aw{k}_{j}", (w / 6, 0.6, 0.05), (-w / 2 + w / 12 + j * w / 6, -0.28, 1.95), M(f"ts_aw{k}_{j % 2}", [awning, (1, 1, 1)][j % 2], 0.6), c, 0.0, rot=(math.radians(-20), 0, 0)); a.parent = e
    box(sn + f"_sb{k}", (w * 0.7, 0.06, 0.34), (0, -0.04, h - 0.35), M("ts_sign", (1, 0.97, 0.9), 0.5), c, 0.02).parent = e
    sets2.text(sn + f"_st{k}", label, (x, y - 0.09, h - 0.35), 0.22, M("ts_signt", (0.2, 0.15, 0.35), 0.5), c)
    return e
def build_townsquare(O=Vector((15800, 0, 0))):
    sn = "townsquare"; c = col(sn); rnd = random.Random(113)
    cyl(sn + "_ground", 70, 0.2, (O.x, O.y + 8, -0.1), M("ts_grass", (0.4, 0.66, 0.26), 0.9), c, 96, bevel=0)
    box(sn + "_plaza", (14, 9, 0.04), (O.x, O.y + 1.5, 0.0), sets2.M_tiles("ts_cobble", (0.82, 0.76, 0.68), (0.72, 0.66, 0.58), (0.5, 0.45, 0.4), 5.0, 0.6, brick=True), c, 0.0)
    shops = [_shop(sn, 0, O.x - 4.2, O.y + 4.6, 2.6, 2.8, (0.95, 0.95, 1.0), (0.2, 0.6, 0.9), c, "CLINIC", (0.3, 0.6, 1.0)),
             _shop(sn, 1, O.x - 1.3, O.y + 4.9, 2.6, 3.2, (1.0, 0.88, 0.7), (0.85, 0.35, 0.2), c, "BAKERY", (1, 0.45, 0.5)),
             _shop(sn, 2, O.x + 1.6, O.y + 4.9, 2.6, 3.0, (0.85, 0.95, 0.8), (0.3, 0.6, 0.3), c, "SCHOOL", (1, 0.8, 0.2)),
             _shop(sn, 3, O.x + 4.5, O.y + 4.6, 2.6, 2.7, (1.0, 0.9, 0.95), (0.7, 0.3, 0.6), c, "MARKET", (0.4, 0.8, 0.4))]
    # fountain in the middle back
    stone = M("ts_stone", (0.8, 0.8, 0.82), 0.6); water = M("ts_water", (0.4, 0.7, 0.95), 0.05, coat=1.0, emit=(0.2, 0.4, 0.6), emit_str=0.3)
    cyl(sn + "_fbase", 1.2, 0.45, (O.x, O.y + 2.3, 0.22), stone, c, 40); cyl(sn + "_fwater", 1.08, 0.05, (O.x, O.y + 2.3, 0.44), water, c, 40)
    cyl(sn + "_fcol", 0.15, 1.2, (O.x, O.y + 2.3, 0.9), stone, c, 16); cyl(sn + "_fbowl", 0.5, 0.15, (O.x, O.y + 2.3, 1.5), stone, c, 24)
    spray = sph(sn + "_fspray", 0.35, (O.x, O.y + 2.3, 1.75), M("ts_spray", (0.8, 0.9, 1.0), 0.1, emit=(0.6, 0.8, 1.0), emit_str=0.8, alpha=0.5), c, seg=16, scale=(1, 1, 0.6))
    # bus stop (right) with a little bus
    box(sn + "_bsroof", (1.6, 0.8, 0.06), (O.x + 5.2, O.y + 1.0, 2.2), M("ts_bs", (0.2, 0.5, 0.85), 0.5), c, 0.02)
    for sx in (-0.7, 0.7): cyl(sn + f"_bsp{sx}", 0.04, 2.2, (O.x + 5.2 + sx, O.y + 1.2, 1.1), stone, c, 8)
    bus = _empty(sn + "_bus", (O.x + 7.5, O.y + 2.6, 0), c)
    box(sn + "_busb", (2.6, 1.1, 1.2), (0, 0, 0.85), M("ts_bus", (1.0, 0.75, 0.1), 0.4, coat=0.4), c, 0.08).parent = bus
    for k in range(3): box(sn + f"_busw{k}", (0.55, 0.05, 0.4), (-0.8 + 0.8 * k, -0.56, 1.1), M("ts_win", (0.9, 0.95, 1.0), 0.1, emit=(1.0, 0.9, 0.7), emit_str=0.8), c, 0.02).parent = bus
    for sx in (-0.8, 0.8): cyl(sn + f"_busw_{sx}", 0.25, 0.15, (sx, -0.56, 0.25), M("ts_tyre", (0.1, 0.1, 0.1), 0.7), c, 20, rot=(math.radians(90), 0, 0)).parent = bus
    # flower boxes, lamp posts, bunting of hearts across the square
    lamps = []
    for k, x in enumerate((-3.0, 3.0)):
        cyl(sn + f"_lpost{k}", 0.05, 2.6, (O.x + x, O.y + 1.6, 1.3), M("ts_post", (0.15, 0.15, 0.2), 0.4, metal=0.5), c, 10)
        lamps.append(sph(sn + f"_lamp{k}", 0.16, (O.x + x, O.y + 1.6, 2.7), M("ts_lamp", (1, 0.9, 0.6), 0.3, emit=(1, 0.85, 0.5), emit_str=3.0), c, seg=14))
    fcol = [(1, 0.3, 0.4), (1, 0.85, 0.2), (0.9, 0.5, 0.95)]
    for k, x in enumerate((-5.4, -2.6, -0.1, 2.9, 5.6)):
        box(sn + f"_fbox{k}", (0.9, 0.35, 0.3), (O.x + x, O.y + 3.6, 0.15), M_wood("ts_fbw", (0.55, 0.35, 0.2), (0.42, 0.26, 0.13)), c, 0.02)
        for j in range(5): sph(sn + f"_fbf{k}_{j}", 0.07, (O.x + x - 0.32 + 0.16 * j, O.y + 3.6, 0.36), M(f"ts_fl{j % 3}", fcol[j % 3], 0.5), c, seg=8)
    hearts = M("ts_heart", (1, 0.3, 0.45), 0.4)
    for k in range(13):
        x = -4.8 + 0.8 * k; z = 3.3 - 0.35 * math.sin(k / 12 * math.pi)
        sph(sn + f"_bh{k}", 0.1, (O.x + x, O.y + 3.0, z), hearts if k % 2 == 0 else M("ts_heart2", (1, 0.85, 0.3), 0.4), c, seg=10, scale=(1, 0.4, 1))
    _sky(sn, O, c, (0.35, 0.6, 1.0), (1.0, 0.9, 0.85)); _clouds(sn, O, c, rnd)
    _sun(sn, O, c, 4.2, (1.0, 0.93, 0.82), 48, -30); _fills(sn, O, c)
    SETS[sn] = dict(origin=O, coll=c, shops=shops, bus=bus, spray=spray, lamps=lamps,
                    cams=_cams("town_wide", O, {"insert:shops": ((O.x, O.y - 2.2, 1.6), (O.x, O.y + 4.6, 2.0), 22),
                                                "insert:bus": ((O.x + 4.5, O.y - 1.5, 1.2), (O.x + 7.0, O.y + 2.6, 0.9), 30)}))
    return SETS[sn]

for _n in ("buildsite", "sunflower", "circus", "cloudland", "icelake", "duckpond", "robotfactory", "townsquare"):
    setattr(sets2, "build_" + _n, globals()["build_" + _n])
