# Diwali week (Ep 16, Diwali Parts 1+2, Diwali songs): the BRO BROS HOUSE COURTYARD (aangan) at origin x=3400.
# Warm yellow house front with a carved double door, two shuttered windows, a marigold + mango-leaf TORAN over the door, marigold
# garlands, a low terracotta boundary wall with potted plants, a wooden JHULA (swing) on the right, a tulsi planter, a RANGOLI spot
# in the centre (built in rings so props can reveal it bit by bit), clay DIYAS along the wall tops and steps, FAIRY LIGHTS on the
# facade, paper star LANTERNS (akash kandil), and a sky dome that props switch between DAY and NIGHT (moon + stars).
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, M_wood, M_tiles, box, cyl, sph, plane, area, col, point

def _cone(name, r1, r2, h, loc, mat, coll, rot=(0, 0, 0), verts=16):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name
    for cc in list(o.users_collection): cc.objects.unlink(o)
    coll.objects.link(o); o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o

def _group(name, c, loc):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc; return g

RANG = [(0.95, 0.1, 0.35), (1.0, 0.75, 0.0), (0.1, 0.45, 1.0), (0.15, 0.75, 0.25), (1.0, 0.45, 0.0), (0.75, 0.15, 0.85), (1.0, 1.0, 1.0)]

def diya(name, loc, c, s=1.0):
    g = _group(name, c, loc)
    clay = M("ag_clay", (0.72, 0.32, 0.12), 0.7, bump=0.3, bump_scale=80)
    b = sph(name + "_b", 0.06 * s, (0, 0, 0.025 * s), clay, c, scale=(1.0, 1.0, 0.45), seg=14); b.parent = g
    oil = cyl(name + "_oil", 0.045 * s, 0.005, (0, 0, 0.045 * s), M("ag_oil", (0.9, 0.7, 0.2), 0.2), c, 14); oil.parent = g
    fl = sph(name + "_flame", 0.016 * s, (0.02 * s, 0, 0.07 * s), M("ag_flame", (1, 0.7, 0.2), 0.5, emit=(1.0, 0.55, 0.12), emit_str=40), c, scale=(0.7, 0.7, 1.7), seg=8); fl.parent = g
    return g, fl

def build_aangan(O=Vector((3400, 0, 0))):
    sn = "aangan"; c = col(sn); rnd = random.Random(16)
    W = 10.0
    stone = M_tiles("ag_floor", (0.86, 0.78, 0.66), (0.78, 0.7, 0.58), (0.55, 0.48, 0.4), 1.6, 0.6)
    box(sn + "_floor", (W + 6, 16, 0.1), (O.x, O.y - 2.0, -0.05), stone, c, 0)
    # ---- sky dome (day/night via material strength + colour keyed by props) ----
    skym = bpy.data.materials.new("ag_sky"); skym.use_nodes = True
    nt = skym.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); grad = nt.nodes.new("ShaderNodeTexGradient")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); ramp = nt.nodes.new("ShaderNodeValToRGB"); mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); mp.inputs["Rotation"].default_value = (0, math.radians(-90), 0)
    nt.links.new(mp.outputs["Vector"], grad.inputs["Vector"]); nt.links.new(grad.outputs["Fac"], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].color = (0.95, 0.85, 0.7, 1); ramp.color_ramp.elements[1].color = (0.3, 0.55, 1.0, 1)
    mix.inputs["Factor"].default_value = 0.0; nt.links.new(ramp.outputs["Color"], mix.inputs["A"]); mix.inputs["B"].default_value = (0.02, 0.03, 0.12, 1)
    nt.links.new(mix.outputs["Result"], em.inputs["Color"]); em.inputs["Strength"].default_value = 2.4; nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    sky = plane(sn + "_sky", (400, 160), (O.x, O.y + 90, 40), skym, c, rot=(math.radians(90), 0, 0))
    for sx in (-1, 1): plane(sn + f"_sky{sx}", (300, 160), (O.x + sx * 90, O.y + 10, 40), skym, c, rot=(math.radians(90), 0, math.radians(90)))
    moon = sph(sn + "_moon", 2.4, (O.x + 20, O.y + 85, 30), M("ag_moon", (1, 0.97, 0.85), 0.5, emit=(1, 0.96, 0.8), emit_str=8), c, seg=24)
    stars = []
    for i in range(70):
        stars.append(sph(sn + f"_star{i}", rnd.uniform(0.08, 0.2), (O.x + rnd.uniform(-90, 90), O.y + 88, rnd.uniform(8, 60)), M("ag_starm", (1, 1, 1), 0.5, emit=(1, 1, 0.95), emit_str=12), c, seg=6))
    # neighbouring houses / trees in the distance
    for i in range(7):
        x = -26 + i * 9 + rnd.uniform(-2, 2); h = rnd.uniform(5, 10)
        box(sn + f"_nb{i}", (rnd.uniform(5, 8), 4, h), (O.x + x, O.y + 22 + rnd.uniform(0, 6), h / 2), M(f"ag_nb{i % 3}", [(0.9, 0.75, 0.6), (0.8, 0.65, 0.7), (0.7, 0.8, 0.75)][i % 3], 0.8), c, 0.05)
    # ---- house front (back of the set) ----
    HY = O.y + 3.2
    wall = M("ag_wall", (0.98, 0.78, 0.35), 0.8, bump=0.15, bump_scale=60)
    trim = M("ag_trim", (0.95, 0.95, 0.92), 0.6)
    box(sn + "_house", (W, 0.3, 6.0), (O.x, HY + 0.15, 3.0), wall, c, 0.02)
    box(sn + "_plinth", (W, 0.5, 0.4), (O.x, HY - 0.1, 0.2), M("ag_plinth", (0.6, 0.25, 0.15), 0.8), c, 0.02)
    for i, z in enumerate((0.13, 0.27)): box(sn + f"_step{i}", (2.6 - i * 0.4, 0.35, 0.14), (O.x, HY - 0.5 + i * 0.17, z - 0.06), M("ag_step", (0.85, 0.8, 0.75), 0.7), c, 0.01)
    box(sn + "_cornice", (W, 0.45, 0.2), (O.x, HY - 0.05, 3.3), trim, c, 0.02)
    # carved double door
    dw = M_wood("ag_door", (0.45, 0.22, 0.1), (0.35, 0.16, 0.06), scale=3, coat=0.3)
    box(sn + "_dframe", (1.9, 0.12, 2.65), (O.x, HY - 0.02, 1.62), M("ag_dframe", (0.3, 0.14, 0.06), 0.5), c, 0.02)
    doors = []
    for sx in (-1, 1):
        d_ = box(sn + f"_door{sx}", (0.78, 0.08, 2.4), (O.x + sx * 0.4, HY - 0.08, 1.6), dw, c, 0.01); doors.append(d_)
        for j in range(3): box(sn + f"_dpanel{sx}{j}", (0.55, 0.02, 0.6), (O.x + sx * 0.4, HY - 0.13, 0.75 + j * 0.78), M("ag_dpanel", (0.55, 0.3, 0.12), 0.5), c, 0.01)
        sph(sn + f"_knob{sx}", 0.04, (O.x + sx * 0.08, HY - 0.15, 1.45), M("ag_brass", (1.0, 0.75, 0.3), 0.25, metal=1.0), c, seg=10)
    # windows with shutters
    for sx in (-1, 1):
        wx = O.x + sx * 2.9
        box(sn + f"_win{sx}", (1.2, 0.05, 1.3), (wx, HY - 0.02, 1.9), M("ag_winglass", (1.0, 0.85, 0.5), 0.2, emit=(1.0, 0.75, 0.4), emit_str=0.6), c, 0)
        box(sn + f"_winframe{sx}", (1.4, 0.1, 1.5), (wx, HY + 0.01, 1.9), trim, c, 0.02)
        for k in (-1, 1): box(sn + f"_shut{sx}{k}", (0.6, 0.05, 1.3), (wx + k * 0.95, HY - 0.06, 1.9), M("ag_shutter", (0.1, 0.5, 0.45), 0.5), c, 0.01)
        box(sn + f"_sill{sx}", (1.5, 0.25, 0.08), (wx, HY - 0.12, 1.2), trim, c, 0.01)
    # TORAN: mango leaves + marigolds above the door, and marigold garlands down the frame
    mari = [M("ag_mari0", (1.0, 0.55, 0.0), 0.8, bump=0.5, bump_scale=200), M("ag_mari1", (1.0, 0.8, 0.05), 0.8, bump=0.5, bump_scale=200)]
    leaf = M("ag_leaf", (0.1, 0.5, 0.12), 0.6)
    for i in range(21):
        x = O.x - 1.0 + i * 0.1; z = 2.98 - 0.06 * math.sin(i / 20 * math.pi)
        sph(sn + f"_tmari{i}", 0.045, (x, HY - 0.16, z), mari[i % 2], c, seg=10)
        if i % 2 == 0: _cone(sn + f"_tleaf{i}", 0.03, 0.0, 0.18, (x, HY - 0.15, z - 0.12), leaf, c, rot=(math.radians(180), 0, 0), verts=6)
    garl = []
    for sx in (-1, 1):
        for j in range(16): garl.append(sph(sn + f"_gm{sx}_{j}", 0.04, (O.x + sx * 0.98, HY - 0.15, 2.9 - j * 0.11), mari[j % 2], c, seg=10))
    # ---- FAIRY LIGHTS along the cornice and down the house corners (off by day) ----
    bulbs = []
    bulbm = [M(f"ag_bulb{k}", (1.0, 0.9, 0.6), 0.3, emit=RANG[k], emit_str=0.0) for k in range(5)]
    for i in range(46):
        x = O.x - 4.6 + i * 0.2; z = 3.12 - 0.1 * abs(math.sin(i / 3.0))
        bulbs.append(sph(sn + f"_fb{i}", 0.025, (x, HY - 0.32, z), bulbm[i % 5], c, seg=8))
    for sx in (-1, 1):
        for j in range(14): bulbs.append(sph(sn + f"_fbv{sx}{j}", 0.025, (O.x + sx * 4.7, HY - 0.32, 3.0 - j * 0.2), bulbm[j % 5], c, seg=8))
    # ---- boundary walls (left & right) with pots, diyas on top ----
    terra = M("ag_terra", (0.75, 0.35, 0.2), 0.85, bump=0.4, bump_scale=30)
    for sx in (-1, 1):
        box(sn + f"_bwall{sx}", (0.3, 7.0, 0.9), (O.x + sx * 4.9, O.y - 0.4, 0.45), terra, c, 0.02)
        box(sn + f"_bcap{sx}", (0.4, 7.1, 0.06), (O.x + sx * 4.9, O.y - 0.4, 0.93), trim, c, 0.01)
    DIYAS, FLAMES = [], []
    for sx in (-1, 1):
        for j in range(9):
            g, fl = diya(sn + f"_wd{sx}_{j}", (O.x + sx * 4.9, O.y - 3.6 + j * 0.8, 0.96), c); DIYAS.append(g); FLAMES.append(fl)
    for j in range(7):
        g, fl = diya(sn + f"_sd{j}", (O.x - 1.05 + j * 0.35, HY - 0.5, 0.075 + 0.0), c); DIYAS.append(g); FLAMES.append(fl)
    potm = M("ag_pot", (0.7, 0.3, 0.15), 0.7)
    for i, (x, y) in enumerate([(-4.3, 2.4), (-4.3, -2.6), (4.3, 2.4), (-2.0, 2.6), (2.0, 2.6)]):
        cyl(sn + f"_pot{i}", 0.2, 0.35, (O.x + x, O.y + y, 0.175), potm, c, 20)
        for k in range(6): sph(sn + f"_plant{i}_{k}", rnd.uniform(0.1, 0.16), (O.x + x + rnd.uniform(-0.12, 0.12), O.y + y + rnd.uniform(-0.12, 0.12), 0.45 + rnd.uniform(0, 0.3)), M(f"ag_pl{k % 2}", [(0.15, 0.55, 0.15), (0.2, 0.65, 0.2)][k % 2], 0.7), c, seg=10)
        if i in (0, 2):
            for k in range(5): sph(sn + f"_flw{i}_{k}", 0.05, (O.x + x + rnd.uniform(-0.15, 0.15), O.y + y + rnd.uniform(-0.15, 0.15), 0.6 + rnd.uniform(0, 0.2)), mari[k % 2], c, seg=8)
    # tulsi planter (left, mid)
    TX, TY = O.x - 3.3, O.y + 1.0
    box(sn + "_tulsi", (0.5, 0.5, 0.75), (TX, TY, 0.375), M("ag_tulsi", (0.95, 0.85, 0.75), 0.6), c, 0.03)
    for k in range(8): sph(sn + f"_tl{k}", rnd.uniform(0.08, 0.13), (TX + rnd.uniform(-0.1, 0.1), TY + rnd.uniform(-0.1, 0.1), 0.85 + rnd.uniform(0, 0.25)), M("ag_pl0", (0.15, 0.55, 0.15), 0.7), c, seg=10)
    # ---- JHULA (swing) on the right ----
    JX, JY = O.x + 3.3, O.y + 0.9
    jw = M_wood("ag_jwood", (0.5, 0.3, 0.15), (0.4, 0.22, 0.1), scale=3)
    for sx in (-0.85, 0.85): box(sn + f"_jpost{sx}", (0.12, 0.12, 2.4), (JX + sx, JY, 1.2), jw, c, 0.01)
    box(sn + "_jbeam", (1.9, 0.14, 0.14), (JX, JY, 2.4), jw, c, 0.01)
    jhula = _group(sn + "_jhula", c, (JX, JY, 2.35))
    seat = box(sn + "_jseat", (1.2, 0.5, 0.08), (0, 0, -1.85), jw, c, 0.01); seat.parent = jhula
    for sx in (-0.55, 0.55):
        ch = cyl(sn + f"_jchain{sx}", 0.01, 1.85, (sx, 0, -0.92), M("ag_chain", (0.7, 0.7, 0.72), 0.3, metal=1.0), c, 6); ch.parent = jhula
    # ---- star LANTERNS (akash kandil) hanging from the cornice ----
    lanterns = []
    lm = [M(f"ag_lant{k}", c_, 0.5, emit=c_, emit_str=0.3) for k, c_ in enumerate([(1.0, 0.3, 0.1), (1.0, 0.75, 0.1), (0.9, 0.2, 0.6)])]
    for i, x in enumerate((-3.6, 3.6, -1.9, 1.9)):
        g = _group(sn + f"_lantern{i}", c, (O.x + x, HY - 0.7, 2.55))
        core = sph(sn + f"_lcore{i}", 0.17, (0, 0, 0), lm[i % 3], c, seg=12); core.parent = g
        for k in range(5):
            a = k / 5 * 2 * math.pi
            sp = _cone(sn + f"_lspike{i}_{k}", 0.08, 0.0, 0.2, (math.cos(a) * 0.2, 0, math.sin(a) * 0.2), lm[i % 3], c, verts=8); sp.rotation_euler = (0, -a + math.pi / 2, 0); sp.parent = g
        tl = box(sn + f"_ltail{i}", (0.02, 0.005, 0.4), (0, 0, -0.42), lm[(i + 1) % 3], c, 0); tl.parent = g
        cyl(sn + f"_lstring{i}", 0.003, 0.5, (O.x + x, HY - 0.7, 2.95), M("ag_chain", (0.7, 0.7, 0.72), 0.3, metal=1.0), c, 4)
        lanterns.append(g)
    # ---- RANGOLI (centre front): concentric rings of petals, hidden until revealed ----
    RX, RY = O.x, O.y - 0.5
    rangoli = []   # list of rings: each a list of objects
    rings = [(0.0, 1, 0.16, 6), (0.32, 8, 0.12, 1), (0.55, 12, 0.11, 0), (0.8, 16, 0.12, 4), (1.05, 20, 0.1, 2), (1.25, 28, 0.07, 3)]
    for ri, (r, n, s, ci) in enumerate(rings):
        ring = []
        for k in range(n):
            a = k / n * 2 * math.pi
            mm = M(f"ag_rang{(ci + (k % 2 if ri > 2 else 0)) % 7}", RANG[(ci + (k % 2 if ri > 2 else 0)) % 7], 0.95, bump=0.6, bump_scale=300)
            o = sph(sn + f"_rg{ri}_{k}", s, (RX + math.cos(a) * r, RY + math.sin(a) * r * 0.95, 0.006), mm, c, scale=(1.6 if ri else 1, 0.8 if ri else 1, 0.04), seg=12)
            o.rotation_euler = (0, 0, a); ring.append(o)
        rangoli.append(ring)
    # rangoli powder bowls next to the rangoli
    bowls = []
    for i in range(5):
        x = RX - 1.0 + i * 0.5
        cyl(sn + f"_bowl{i}", 0.09, 0.05, (x, RY - 1.75, 0.025), M("ag_bowl", (0.85, 0.85, 0.85), 0.3, metal=0.6), c, 16)
        bowls.append(sph(sn + f"_pow{i}", 0.075, (x, RY - 1.75, 0.05), M(f"ag_rang{i}", RANG[i], 0.95, bump=0.6, bump_scale=300), c, scale=(1, 1, 0.4), seg=12))
    # ---- lights: DAY set (sun + fills) and NIGHT set (warm diya/fairy glow + moonlight) ----
    sun = bpy.data.objects.new(sn + "_sunlight", bpy.data.lights.new(sn + "_sunlight", "SUN")); c.objects.link(sun)
    sun.data.energy = 4.2; sun.data.color = (1.0, 0.93, 0.82); sun.data.angle = math.radians(2.5); sun.rotation_euler = (math.radians(50), 0, math.radians(-35))
    day = [sun, area(sn + "_skyfill", (O.x, O.y - 4, 6.0), (O.x, O.y + 2, 0.5), 500, 8.0, c, (0.75, 0.85, 1.0)),
           area(sn + "_front", (O.x + 1.5, O.y - 5.0, 2.5), (O.x, O.y + 1.0, 0.9), 320, 4.0, c, (1.0, 0.95, 0.9))]
    night = [area(sn + "_moonfill", (O.x - 2, O.y - 4, 5.0), (O.x, O.y + 1, 0.5), 0, 8.0, c, (0.45, 0.55, 1.0)),
             area(sn + "_warmfront", (O.x + 1.0, O.y - 4.0, 2.2), (O.x, O.y + 0.5, 0.9), 0, 4.0, c, (1.0, 0.7, 0.4)),
             point(sn + "_doorglow", (O.x, HY - 0.8, 2.6), 0, c, (1.0, 0.7, 0.35), 0.3),
             point(sn + "_wallglowL", (O.x - 4.4, O.y - 0.4, 1.4), 0, c, (1.0, 0.6, 0.25), 0.3),
             point(sn + "_wallglowR", (O.x + 4.4, O.y - 0.4, 1.4), 0, c, (1.0, 0.6, 0.25), 0.3),
             point(sn + "_rangglow", (RX, RY - 0.5, 1.6), 0, c, (1.0, 0.75, 0.45), 0.4)]
    SETS[sn] = dict(origin=O, coll=c, skymix=mix, skyem=em, moon=moon, stars=stars, bulbs=bulbm, diyas=DIYAS, flames=FLAMES, lanterns=lanterns, lanternm=lm,
                    rangoli=rangoli, rang_xy=(RX, RY), bowls=bowls, jhula=jhula, doors=doors, day=day, night=night,
                    cams={"aangan_wide": ((O.x, O.y - 7.0, 1.8), (O.x, O.y + 1.0, 1.2), 20),
                          "low_wide": ((O.x - 0.8, O.y - 6.0, 0.45), (O.x + 0.1, O.y + 1.0, 1.4), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.6, 3.4), (O.x, O.y + 0.4, 0.4), 20),
                          "insert:rangoli": ((RX + 0.3, RY - 2.6, 2.4), (RX, RY, 0.0), 26),
                          "insert:door": ((O.x + 0.6, O.y - 2.6, 1.6), (O.x, HY, 2.0), 22),
                          "insert:diyas": ((O.x - 3.4, O.y - 2.8, 1.3), (O.x - 4.9, O.y - 0.8, 0.95), 28),
                          "insert:jhula": ((JX - 1.4, JY - 2.8, 1.4), (JX, JY, 0.8), 24),
                          "insert:sky": ((O.x, O.y - 3.0, 1.2), (O.x + 6, O.y + 40, 18), 18)})
    return SETS[sn]

sets2.build_aangan = build_aangan
