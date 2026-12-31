# Song 38: BUBBLE GUM BEACH candy-land stage (origin x=5600). Pastel sunset-pink sky wall with a big cartoon WAVE, mint and pink sand
# floor with candy stripes, a giant GUMBALL MACHINE (centre back) whose crank turns, a GIANT PINK BUBBLE that grows and POPS on the
# chorus, giant swirl LOLLIPOPS that spin, candy-cane palm trees, a SURFBOARD that rides the wave in the bridge, scattered gumballs,
# and floating bubbles all song.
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
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.03
    t = bpy.data.objects.new(name, cu); c.objects.link(t); t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t

def build_candy(O=Vector((5600, 0, 0))):
    sn = "candy"; c = col(sn); rnd = random.Random(38)
    W, H = 10.0, 4.4
    sky = M("cd_sky", (1.0, 0.75, 0.82), 0.9, emit=(1.0, 0.72, 0.8), emit_str=0.7)
    sand = sets2.M_tiles("cd_sand", (1.0, 0.88, 0.9), (0.75, 0.97, 0.9), scale=1.2, rough=0.6)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2, -0.05), sand, c, 0)
    box(sn + "_back", (W, 0.1, H + 1), (O.x, O.y + 3.6, H / 2), sky, c, 0)
    for nm, x in (("_left", -W / 2), ("_right", W / 2)):
        box(sn + nm, (0.1, 14, H + 1), (O.x + x, O.y - 2, H / 2), sky, c, 0)
    box(sn + "_front", (W, 0.1, H + 1), (O.x, O.y - 8.6, H / 2), sky, c, 0)
    box(sn + "_top", (W, 14, 0.1), (O.x, O.y - 2, H + 0.5), M("cd_top", (1.0, 0.8, 0.88), 0.9), c, 0)
    # cartoon wave on the back wall (layered blobs) + sea strip
    sea = M("cd_sea", (0.3, 0.75, 1.0), 0.3, emit=(0.3, 0.7, 1.0), emit_str=0.5)
    foam = M("cd_foam", (1, 1, 1), 0.5, emit=(1, 1, 1), emit_str=0.6)
    box(sn + "_sea", (W, 0.08, 1.1), (O.x, O.y + 3.52, 0.85), sea, c, 0)
    wave = _grp(sn + "_wave", c, (O.x - 3.0, O.y + 3.45, 1.4))
    for k in range(7):
        a = k / 6 * math.pi * 0.9
        _p(sph(sn + f"_wv{k}", 0.55 - k * 0.04, (math.cos(a) * 0.9, 0, math.sin(a) * 0.9), sea, c, scale=(1, 0.15, 1), seg=14), wave)
        _p(sph(sn + f"_wf{k}", 0.16, (math.cos(a) * 1.35, -0.05, math.sin(a) * 1.35), foam, c, scale=(1, 0.3, 1), seg=10), wave)
    # sun + sign
    sph(sn + "_sun", 0.6, (O.x + 3.4, O.y + 3.5, 3.4), M("cd_sun", (1.0, 0.85, 0.35), 0.3, emit=(1.0, 0.8, 0.3), emit_str=3.0), c, scale=(1, 0.2, 1), seg=20)
    signm = M("cd_sign", (1.0, 0.3, 0.6), 0.3, coat=0.8, emit=(1.0, 0.3, 0.6), emit_str=0.6)
    _txt(sn + "_signtxt", "BUBBLE GUM BEACH", (O.x + 0.4, O.y + 3.45, 3.75), 0.38, signm, c)
    # ---- gumball machine (centre back) ----
    GX, GY = O.x + 0.0, O.y + 2.7
    red = M("cd_red", (0.92, 0.12, 0.2), 0.3, coat=0.8)
    gm = _grp(sn + "_gumball", c, (GX, GY, 0))
    _p(cyl(sn + "_gmbase", 0.55, 1.0, (0, 0, 0.5), red, c, 32), gm)
    _p(cyl(sn + "_gmtop", 0.6, 0.1, (0, 0, 1.05), red, c, 32), gm)
    glass = M("cd_glass", (0.85, 0.95, 1.0), 0.05, coat=1.0)
    _p(sph(sn + "_gmglobe", 0.75, (0, 0, 1.8), glass, c, seg=32), gm)
    balls = [M(f"cd_ball{i}", cc, 0.25, coat=0.8) for i, cc in enumerate([(1, 0.3, 0.55), (0.3, 0.75, 1.0), (1, 0.85, 0.2), (0.45, 0.9, 0.4), (0.7, 0.45, 1.0)])]
    for k in range(34):
        a = rnd.random() * 6.283; r = rnd.random() * 0.55; z = 1.2 + rnd.random() * 0.55
        _p(sph(sn + f"_gb{k}", 0.12, (math.cos(a) * r, math.sin(a) * r - 0.05, z), balls[k % 5], c, seg=10), gm)
    _p(sph(sn + "_gmcap", 0.15, (0, 0, 2.6), red, c, seg=14), gm)
    crank = _grp(sn + "_crank", c, (0, -0.57, 0.6), gm)
    _p(cyl(sn + "_crk", 0.17, 0.06, (0, 0, 0), M("cd_silver", (0.85, 0.85, 0.9), 0.2, metal=0.9), c, 20, rot=(math.radians(90), 0, 0)), crank)
    _p(box(sn + "_crkh", (0.32, 0.05, 0.06), (0, -0.04, 0), M("cd_silver", (0.85, 0.85, 0.9), 0.2, metal=0.9), c, 0.01), crank)
    _p(box(sn + "_chute", (0.22, 0.12, 0.16), (0, -0.55, 0.28), M("cd_silver", (0.85, 0.85, 0.9), 0.2, metal=0.9), c, 0.02), gm)
    # ---- giant pink bubble (hidden scale, props grow it) floats above the kids ----
    bub = M("cd_bubble", (1.0, 0.45, 0.72), 0.08, coat=1.0, emit=(1.0, 0.4, 0.7), emit_str=0.3)
    BUB = _grp(sn + "_bigbubble", c, (O.x, O.y - 0.6, 2.9))
    _p(sph(sn + "_bigbub", 0.6, (0, 0, 0), bub, c, seg=32), BUB)
    _p(sph(sn + "_bigbubhl", 0.12, (-0.25, -0.5, 0.25), M("cd_hl", (1, 1, 1), 0.1, emit=(1, 1, 1), emit_str=2.0), c, scale=(1, 0.4, 0.7), seg=10), BUB)
    # ---- lollipops ----
    stickm = M("cd_stick", (0.98, 0.97, 0.95), 0.5)
    lollis = []
    for k, (x, y, cc1, cc2) in enumerate([(-3.4, 2.4, (1, 0.35, 0.6), (1, 1, 1)), (3.4, 2.4, (0.3, 0.8, 1.0), (1, 1, 1)),
                                         (-4.3, 0.2, (1, 0.8, 0.2), (1, 0.4, 0.3)), (4.3, 0.2, (0.5, 0.9, 0.4), (1, 1, 1))]):
        cyl(sn + f"_lst{k}", 0.05, 2.0, (O.x + x, O.y + y, 1.0), stickm, c, 10)
        lp = _grp(sn + f"_lolli{k}", c, (O.x + x, O.y + y - 0.02, 2.3))
        lm = sets2.M_tiles(f"cd_swirl{k}", cc1, cc2, scale=4.0, rough=0.25)
        _p(cyl(sn + f"_lh{k}", 0.6, 0.12, (0, 0, 0), lm, c, 40, rot=(math.radians(90), 0, 0)), lp)
        _p(cyl(sn + f"_lr{k}", 0.62, 0.1, (0, 0.01, 0), M(f"cd_lrim{k}", cc1, 0.3, coat=0.7), c, 40, rot=(math.radians(90), 0, 0)), lp)
        lollis.append(lp)
    # candy-cane palm trees (front corners)
    cane = sets2.M_tiles("cd_cane", (0.95, 0.15, 0.2), (1, 1, 1), scale=6.0, rough=0.3)
    leaf = M("cd_leaf", (0.4, 0.95, 0.6), 0.5, coat=0.3)
    for k, x in enumerate((-4.2, 4.2)):
        cyl(sn + f"_trunk{k}", 0.11, 3.0, (O.x + x, O.y - 3.2, 1.5), cane, c, 14)
        for j in range(6):
            a = j / 6 * 6.283
            sph(sn + f"_pl{k}{j}", 0.18, (O.x + x + math.cos(a) * 0.45, O.y - 3.2 + math.sin(a) * 0.45, 3.0), leaf, c, scale=(2.4 if j % 2 else 1.6, 0.6, 0.25), seg=10).rotation_euler = (0, math.radians(-15), a)
    # surfboard (bridge)
    surf = _grp(sn + "_surf", c, (O.x - 6.5, O.y + 3.3, 1.2))
    _p(sph(sn + "_surfb", 0.4, (0, 0, 0), M("cd_surfb", (1.0, 0.85, 0.2), 0.3, coat=0.8), c, scale=(2.6, 0.15, 0.6), seg=20), surf)
    _p(box(sn + "_surfs", (2.0, 0.08, 0.06), (0, -0.05, 0), M("cd_surfs", (1.0, 0.35, 0.55), 0.3), c, 0.02), surf)
    # scattered giant gumballs on the floor
    for k, (x, y) in enumerate([(-2.6, 2.0), (2.7, 2.1), (-4.0, -1.4), (3.2, -2.8), (-1.6, 2.4), (1.7, 2.5)]):
        sph(sn + f"_fgb{k}", 0.22, (O.x + x, O.y + y, 0.22), balls[k % 5], c, seg=16)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.2), (O.x, O.y - 0.4, 1.0), 360, 4.0, c, (1.0, 0.96, 0.95))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 190, 3.0, c, (0.95, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H), (O.x, O.y - 0.4, 0), 240, 6.0, c, (1.0, 0.95, 0.97))
    area(sn + "_rimp", (O.x - 3.8, O.y + 2.0, 3.0), (O.x, O.y - 0.8, 1.0), 160, 2.0, c, (1.0, 0.5, 0.75))
    area(sn + "_rimc", (O.x + 3.8, O.y + 2.0, 3.0), (O.x, O.y - 0.8, 1.0), 160, 2.0, c, (0.5, 0.85, 1.0))
    SETS[sn] = dict(origin=O, coll=c, gumball=gm, crank=crank, bubble=BUB, bubmat=bub, lollis=lollis, wave=wave, surf=surf,
                    cams={"candy_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.4), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.5), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.4), (O.x, O.y + 0.4, 0.5), 20),
                          "insert:gumball": ((GX + 0.9, O.y + 0.4, 1.9), (GX, GY, 1.5), 28),
                          "insert:lolli": ((O.x - 2.5, O.y + 0.6, 2.3), (O.x - 3.4, O.y + 2.4, 2.2), 30),
                          "insert:wave": ((O.x - 1.5, O.y + 0.3, 2.0), (O.x - 3.0, O.y + 3.4, 1.7), 26)})
    return SETS[sn]

sets2.build_candy = build_candy
