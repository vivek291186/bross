# Ep 21 Space Rescue: PLANET WOBBLE (origin x=3800). A friendly candy-coloured alien planet: soft teal jelly ground with
# glowing spots, giant glowing mushrooms, crystal clusters (colour-changing via props), wobbly jelly bounce pads, round rocks,
# a purple sky with two big moons + a ringed planet + twinkling stars, floating bubbles, and BLIP's little dome house.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, plane, area, col, point

FR = 16001

def _cone(name, r1, r2, h, loc, mat, coll, verts=24):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=h, location=loc)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    coll.objects.link(o); o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o

def mushroom(name, loc, c, h, r, capm, stemm, spotm, rnd):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    st = cyl(name + "_stem", r * 0.22, h, (0, 0, h / 2), stemm, c, 20); st.parent = g
    cap = sph(name + "_cap", r, (0, 0, h), capm, c, scale=(1, 1, 0.55), seg=28); cap.parent = g
    for k in range(7):
        a = rnd.uniform(0, 6.28); e = rnd.uniform(0.25, 0.8)
        sp = sph(name + f"_spot{k}", r * 0.13, (math.cos(a) * r * e * 0.95, math.sin(a) * r * e * 0.95, h + r * 0.55 * math.sqrt(max(0, 1 - e * e)) * 0.98), spotm, c, seg=10, scale=(1, 1, 0.4)); sp.parent = g
    return g

def crystal(name, loc, c, mat, rnd, n=5, s=1.0):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    for k in range(n):
        h = rnd.uniform(0.35, 0.9) * s
        cr = _cone(name + f"_{k}", 0.09 * s, 0.0, h, (0, 0, h / 2), mat, c, verts=6); cr.parent = g
        cr.rotation_euler = (rnd.uniform(-0.45, 0.45), rnd.uniform(-0.45, 0.45), rnd.uniform(0, 6))
    return g

def build_planet(O=Vector((3800, 0, 0))):
    sn = "planet"; c = col(sn); rnd = random.Random(21)
    ground = M("pl_ground", (0.25, 0.75, 0.70), 0.35, bump=0.35, bump_scale=8, coat=0.6)
    glowspot = M("pl_glowspot", (0.6, 1.0, 0.9), 0.3, emit=(0.4, 1.0, 0.85), emit_str=1.2)
    capm = [M("pl_cap0", (0.95, 0.30, 0.65), 0.4, emit=(0.95, 0.3, 0.65), emit_str=0.5, coat=0.6),
            M("pl_cap1", (0.55, 0.35, 1.0), 0.4, emit=(0.5, 0.3, 1.0), emit_str=0.5, coat=0.6),
            M("pl_cap2", (1.0, 0.70, 0.15), 0.4, emit=(1.0, 0.65, 0.1), emit_str=0.5, coat=0.6)]
    stemm = M("pl_stem", (0.98, 0.95, 0.85), 0.6); spotm = M("pl_spot", (1, 1, 1), 0.4, emit=(1, 1, 1), emit_str=0.8)
    crys = [M(f"pl_crys{i}", col_, 0.1, emit=col_, emit_str=2.0, coat=1.0) for i, col_ in enumerate([(0.3, 0.6, 1.0), (1.0, 0.3, 0.6), (0.4, 1.0, 0.5), (1.0, 0.85, 0.2)])]
    jelly = M("pl_jelly", (0.98, 0.45, 0.75), 0.15, coat=1.0, emit=(1.0, 0.4, 0.7), emit_str=0.3)
    rock = M("pl_rock", (0.55, 0.45, 0.75), 0.8, bump=0.6, bump_scale=10)
    # ground: big soft dome-ish floor + gentle hills
    box(sn + "_ground", (120, 90, 0.2), (O.x, O.y + 15, -0.1), ground, c, 0)
    for i, (x, y, r, hh) in enumerate([(-12, 10, 7, 1.6), (12, 12, 8, 2.0), (-24, 22, 10, 3.0), (22, 26, 11, 3.6), (0, 34, 12, 4.0)]):
        sph(sn + f"_hill{i}", r, (O.x + x, O.y + y, -r + hh), ground, c, seg=32, scale=(1.5, 1, 1))
    for i in range(40):   # glowing ground spots
        x, y = rnd.uniform(-9, 9), rnd.uniform(-5, 9)
        if abs(x) < 2.6 and -3.0 < y < 1.5: continue
        sph(sn + f"_gs{i}", rnd.uniform(0.06, 0.16), (O.x + x, O.y + y, 0.0), glowspot, c, seg=10, scale=(1, 1, 0.15))
    # mushrooms
    MUSH = []
    for i, (x, y, h, r) in enumerate([(-4.6, 2.8, 2.6, 1.3), (-6.8, 0.6, 1.8, 0.9), (4.8, 3.2, 3.0, 1.5), (6.6, 0.2, 1.6, 0.8), (-2.6, 6.0, 3.4, 1.7), (3.0, 6.6, 2.2, 1.1), (-8.5, 4.5, 2.4, 1.2), (8.6, 4.0, 2.0, 1.0)]):
        MUSH.append(mushroom(sn + f"_mush{i}", (O.x + x, O.y + y, 0), c, h, r, capm[i % 3], stemm, spotm, rnd))
    # crystals (props may recolour / pulse them)
    CRYS = []
    for i, (x, y, s) in enumerate([(-3.4, 1.4, 1.2), (3.6, 1.0, 1.1), (-5.6, -1.4, 0.9), (5.4, -1.6, 0.9), (-1.0, 3.6, 1.0), (1.6, 3.2, 1.3)]):
        CRYS.append((crystal(sn + f"_crys{i}", (O.x + x, O.y + y, 0), c, crys[i % 4], rnd, n=6, s=s), crys[i % 4]))
    # jelly bounce pads
    PADS = []
    for i, (x, y) in enumerate([(-2.0, 0.6), (0.0, 1.2), (2.0, 0.6)]):
        p_ = sph(sn + f"_pad{i}", 0.55, (O.x + x, O.y + y, 0.0), jelly, c, seg=24, scale=(1, 1, 0.25)); PADS.append(p_)
    for i in range(10):
        x, y = rnd.uniform(-8, 8), rnd.uniform(2, 9)
        sph(sn + f"_rock{i}", rnd.uniform(0.2, 0.6), (O.x + x, O.y + y, 0.0), rock, c, seg=12, scale=(1.2, 1, 0.7))
    # Blip's dome house (back-left)
    HX, HY = O.x - 3.6, O.y + 4.6
    sph(sn + "_house", 1.1, (HX, HY, 0.0), M("pl_house", (0.75, 0.95, 1.0), 0.1, coat=1.0, emit=(0.6, 0.9, 1.0), emit_str=0.3), c, seg=32, scale=(1, 1, 0.9))
    sph(sn + "_door", 0.38, (HX + 0.5, HY - 0.85, 0.2), M("pl_door", (1.0, 0.85, 0.3), 0.3, emit=(1, 0.8, 0.3), emit_str=1.0), c, seg=16, scale=(1, 0.3, 1.3))
    cyl(sn + "_antenna", 0.025, 0.9, (HX, HY, 1.35), stemm, c, 8)
    sph(sn + "_antball", 0.09, (HX, HY, 1.85), M("pl_antball", (1, 0.3, 0.3), 0.3, emit=(1, 0.2, 0.2), emit_str=4.0), c, seg=12)
    # sky: deep purple gradient, two moons, ringed planet, stars
    skym = sets2.M_sky_window("pl_skym", top=(0.10, 0.04, 0.30), bottom=(0.55, 0.25, 0.70), strength=1.6, trees=False)
    plane(sn + "_sky", (500, 200), (O.x, O.y + 80, 40), skym, c, rot=(math.radians(90), 0, 0))
    plane(sn + "_skyl", (300, 200), (O.x - 70, O.y + 20, 40), skym, c, rot=(math.radians(90), 0, math.radians(90)))
    plane(sn + "_skyr", (300, 200), (O.x + 70, O.y + 20, 40), skym, c, rot=(math.radians(90), 0, math.radians(90)))
    plane(sn + "_skyt", (300, 300), (O.x, O.y + 20, 60), skym, c)
    sph(sn + "_moonA", 6.0, (O.x - 18, O.y + 70, 26), M("pl_moonA", (1.0, 0.85, 0.6), 0.8, emit=(1.0, 0.85, 0.6), emit_str=1.4), c, seg=32)
    sph(sn + "_moonB", 3.0, (O.x + 22, O.y + 72, 34), M("pl_moonB", (0.6, 0.9, 1.0), 0.8, emit=(0.6, 0.9, 1.0), emit_str=1.4), c, seg=24)
    pr = sph(sn + "_ringp", 5.0, (O.x + 8, O.y + 75, 16), M("pl_ringp", (0.95, 0.55, 0.35), 0.7, emit=(0.95, 0.5, 0.3), emit_str=0.9), c, seg=32)
    bpy.ops.mesh.primitive_torus_add(major_radius=8.0, minor_radius=0.7, location=(O.x + 8, O.y + 75, 16), rotation=(math.radians(70), math.radians(15), 0))
    rg = bpy.context.active_object; rg.name = sn + "_ring"
    for cc in list(rg.users_collection): cc.objects.unlink(rg)
    c.objects.link(rg); rg.scale = (1, 1, 0.08); rg.data.materials.append(M("pl_ringm", (1.0, 0.85, 0.6), 0.6, emit=(1, 0.85, 0.6), emit_str=0.8))
    starm = M("pl_star", (1, 1, 1), 0.5, emit=(1, 1, 1), emit_str=5.0)
    for i in range(160):
        a = rnd.uniform(-1.2, 1.2); e = rnd.uniform(0.25, 1.0)
        sph(sn + f"_star{i}", rnd.uniform(0.08, 0.2), (O.x + math.sin(a) * 75, O.y + 20 + math.cos(a) * 75, 8 + e * 45), starm, c, seg=6)
    # floating bubbles
    bubm = M("pl_bub", (0.8, 0.95, 1.0), 0.05, alpha=0.35, coat=1.0)
    BUBS = []
    for i in range(14):
        b = sph(sn + f"_bub{i}", rnd.uniform(0.08, 0.2), (0, 0, 0), bubm, c, seg=14)
        bx, by, bz, ph = rnd.uniform(-6, 6), rnd.uniform(-1, 6), rnd.uniform(0.6, 2.6), rnd.uniform(0, 6)
        for f in range(1, FR, 16):
            t = f / 120.0 + ph
            b.location = (O.x + bx + 0.5 * math.sin(t), O.y + by + 0.3 * math.cos(t * 0.7), bz + 0.4 * math.sin(t * 1.3))
            b.keyframe_insert("location", frame=f)
        BUBS.append(b)
    # mushrooms gently wobble
    for i, g in enumerate(MUSH):
        for f in range(1, FR, 12):
            g.scale = (1 + 0.03 * math.sin(f / 30.0 + i), 1 + 0.03 * math.sin(f / 30.0 + i), 1 - 0.03 * math.sin(f / 30.0 + i))
            g.keyframe_insert("scale", frame=f)
    # lights: soft purple sky fill + warm key + teal bounce + mushroom glows
    sun = bpy.data.objects.new(sn + "_sunlight", bpy.data.lights.new(sn + "_sunlight", "SUN")); c.objects.link(sun)
    sun.data.energy = 2.6; sun.data.color = (1.0, 0.85, 0.95); sun.data.angle = math.radians(5); sun.rotation_euler = (math.radians(50), 0, math.radians(-140))
    area(sn + "_skyfill", (O.x, O.y - 4, 6.5), (O.x, O.y + 2, 0.5), 650, 9.0, c, (0.75, 0.65, 1.0))
    area(sn + "_front", (O.x + 1.4, O.y - 5.2, 2.6), (O.x, O.y + 1.0, 0.9), 420, 4.0, c, (1.0, 0.92, 0.9))
    area(sn + "_bounce", (O.x, O.y - 1.0, 0.05), (O.x, O.y - 1.0, 2.0), 120, 6.0, c, (0.5, 1.0, 0.9))
    for i, g in enumerate(MUSH[:4]):
        point(sn + f"_mglow{i}", (g.location.x, g.location.y, 1.4), 60, c, color=[(1, 0.4, 0.7), (0.6, 0.4, 1.0), (1, 0.7, 0.2)][i % 3], radius=0.6)
    SETS[sn] = dict(origin=O, coll=c, crystals=CRYS, pads=PADS, house=(HX, HY), mush=MUSH,
                    cams={"planet_wide": ((O.x + 0.1, O.y - 5.4, 1.6), (O.x, O.y + 1.4, 1.1), 24),
                          "low_wide": ((O.x - 1.2, O.y - 5.0, 0.5), (O.x + 0.2, O.y + 1.4, 1.4), 22),
                          "high_wide": ((O.x + 0.3, O.y - 6.0, 3.4), (O.x, O.y + 0.8, 0.5), 24),
                          "insert:house": ((HX + 1.6, HY - 3.2, 1.2), (HX + 0.3, HY - 0.4, 0.8), 30),
                          "insert:sky": ((O.x + 0.5, O.y - 1.5, 1.2), (O.x + 4, O.y + 70, 22), 24),
                          "insert:crystal": ((O.x - 2.2, O.y - 0.6, 0.8), (O.x - 3.4, O.y + 1.4, 0.6), 30),
                          "insert:pads": ((O.x + 0.4, O.y - 3.4, 0.9), (O.x, O.y + 0.9, 0.3), 26)})
    return SETS[sn]

sets2.build_planet = build_planet
