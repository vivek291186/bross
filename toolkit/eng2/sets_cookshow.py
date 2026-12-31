# Song 35: VEGGIE KITCHEN cooking show (origin x=4800). Warm TV-studio kitchen: sunflower-yellow walls, red/white checker floor, a long
# counter behind the kids with a STOVE and a giant bubbling SOUP POT (centre), a cutting board with a CARROT (left), a big PEPPER SHAKER
# (right), cartoon VEGGIE friends with eyes on the counter (tomato, potato, onion, peas pod), a ROLY POLY TOMATO on the floor that can
# roll away under a little round TABLE (front left), copper pans hanging on the back wall, a "VEGGIE KITCHEN" sign and string lights.
import bpy, math, random
from mathutils import Vector
import sets2
from sets2 import SETS, M, box, cyl, sph, plane, area, col

def _grp(name, c, loc, parent=None):
    g = bpy.data.objects.new(name, None); c.objects.link(g); g.location = loc
    if parent: g.parent = parent
    return g
def _p(o, parent): o.parent = parent; return o
def _txt(name, body, loc, size, mat, c, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.015
    t = bpy.data.objects.new(name, cu); c.objects.link(t); t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t
def _eyes(name, g, z, y, r, sep, c, eye, wht):
    for sx in (-1, 1):
        _p(sph(name + f"_ew{sx}", r, (sx * sep, y, z), wht, c, seg=10), g)
        _p(sph(name + f"_ep{sx}", r * 0.55, (sx * sep, y - r * 0.7, z), eye, c, seg=8), g)

def build_cookshow(O=Vector((4800, 0, 0))):
    sn = "cookshow"; c = col(sn); rnd = random.Random(35)
    W, H = 10.0, 4.0
    wall = M("ck_wall", (1.0, 0.78, 0.25), 0.8); tile = sets2.M_tiles("ck_tile", (1.0, 1.0, 0.97), (0.95, 0.95, 0.92), (0.75, 0.75, 0.72), scale=6.0, rough=0.2)
    box(sn + "_floor", (W, 14, 0.1), (O.x, O.y - 2, -0.05), sets2.M_tiles("ck_floor", (0.85, 0.12, 0.1), (0.98, 0.96, 0.92), scale=2.0, rough=0.35), c, 0)
    box(sn + "_ceil", (W, 14, 0.1), (O.x, O.y - 2, H + 0.05), M("ck_ceil", (0.98, 0.96, 0.9), 0.9), c, 0)
    box(sn + "_back", (W, 0.12, H), (O.x, O.y + 3.3, H / 2), wall, c, 0)
    box(sn + "_splash", (W, 0.14, 1.1), (O.x, O.y + 3.24, 1.45), tile, c, 0)
    for nm, x in (("_left", -W / 2), ("_right", W / 2)):
        box(sn + nm, (0.12, 14, H), (O.x + x, O.y - 2, H / 2), wall, c, 0)
    box(sn + "_front", (W, 0.12, H), (O.x, O.y - 8.4, H / 2), wall, c, 0)
    # ---- sign ----
    red = M("ck_red", (0.9, 0.12, 0.1), 0.35, coat=0.5)
    box(sn + "_signb", (3.6, 0.06, 0.8), (O.x, O.y + 3.2, 3.25), M("ck_signb", (0.95, 0.25, 0.15), 0.4, coat=0.4), c, 0.08)
    _txt(sn + "_signtxt", "VEGGIE KITCHEN", (O.x, O.y + 3.15, 3.25), 0.42, M("ck_signtxt", (1, 1, 0.92), 0.3, emit=(1, 0.98, 0.85), emit_str=1.5), c)
    # string lights
    bulbs = [M(f"ck_bulb{i}", cc, 0.3, emit=cc, emit_str=3.0) for i, cc in enumerate([(1, 0.3, 0.2), (1, 0.85, 0.2), (0.3, 0.9, 0.3), (0.3, 0.6, 1.0)])]
    for k in range(17):
        x = -4.0 + k * 0.5; z = 3.85 - 0.18 * math.sin(math.pi * (k % 4) / 4)
        sph(sn + f"_sl{k}", 0.06, (O.x + x, O.y + 3.15, z), bulbs[k % 4], c, seg=8)
    # ---- counter + stove ----
    cab = M("ck_cab", (0.25, 0.55, 0.85), 0.5, coat=0.3); top = sets2.M_wood("ck_top", (0.85, 0.65, 0.42), (0.7, 0.5, 0.32))
    box(sn + "_cab", (8.6, 0.8, 0.9), (O.x, O.y + 2.55, 0.45), cab, c, 0.03)
    box(sn + "_top", (8.8, 0.9, 0.08), (O.x, O.y + 2.55, 0.94), top, c, 0.02)
    for k in range(6):
        cyl(sn + f"_knob{k}", 0.04, 0.05, (O.x - 3.6 + k * 1.44, O.y + 2.13, 0.6), M("ck_knob", (0.95, 0.95, 0.95), 0.3), c, 10, rot=(math.radians(90), 0, 0))
    box(sn + "_stove", (1.4, 0.75, 0.06), (O.x, O.y + 2.55, 1.0), M("ck_stove", (0.1, 0.1, 0.12), 0.3, metal=0.4), c, 0.02)
    flame = M("ck_flame", (1.0, 0.45, 0.1), 0.3, emit=(1.0, 0.4, 0.05), emit_str=4.0)
    cyl(sn + "_burner", 0.42, 0.02, (O.x, O.y + 2.55, 1.04), flame, c, 24)
    # giant soup pot
    potm = M("ck_pot", (0.95, 0.35, 0.2), 0.25, coat=0.7); soup = M("ck_soup", (0.95, 0.4, 0.12), 0.2, emit=(0.9, 0.35, 0.1), emit_str=0.6)
    pot = _grp(sn + "_pot", c, (O.x, O.y + 2.55, 1.05))
    _p(cyl(sn + "_potb", 0.55, 0.75, (0, 0, 0.38), potm, c, 32), pot)
    _p(cyl(sn + "_potrim", 0.58, 0.06, (0, 0, 0.76), potm, c, 32), pot)
    _p(cyl(sn + "_soup", 0.52, 0.02, (0, 0, 0.72), soup, c, 32), pot)
    for sx in (-1, 1):
        _p(box(sn + f"_poth{sx}", (0.22, 0.08, 0.06), (sx * 0.66, 0, 0.62), potm, c, 0.02), pot)
    ladle = _grp(sn + "_ladle", c, (0.15, 0.1, 0.72), pot)
    _p(cyl(sn + "_ladh", 0.025, 0.9, (0, 0, 0.42), M("ck_lad", (0.85, 0.85, 0.88), 0.2, metal=0.9), c, 8, rot=(math.radians(15), 0, 0)), ladle)
    # cutting board + carrot (left)
    box(sn + "_board", (1.0, 0.55, 0.05), (O.x - 2.4, O.y + 2.5, 1.0), sets2.M_wood("ck_board", (0.8, 0.6, 0.38), (0.65, 0.45, 0.28)), c, 0.02)
    orng = M("ck_carrot", (1.0, 0.45, 0.05), 0.5); leaf = M("ck_leaf", (0.2, 0.75, 0.2), 0.6)
    eye = M("ck_eye", (0.03, 0.03, 0.03), 0.3); wht = M("ck_white", (1, 1, 1), 0.3)
    carrot = _grp(sn + "_carrot", c, (O.x - 2.5, O.y + 2.45, 1.05))
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.13, radius2=0.02, depth=0.7, location=(0, 0, 0.35))
    o = bpy.context.active_object; o.name = sn + "_carb"
    for cc in list(o.users_collection): cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(orng); o.rotation_euler = (math.radians(180), 0, 0); o.location = (0, 0, 0.36); o.parent = carrot
    for k in range(3):
        _p(sph(sn + f"_carl{k}", 0.05, ((k - 1) * 0.05, 0, 0.78), leaf, c, scale=(0.5, 0.5, 2.0), seg=8), carrot)
    _eyes(sn + "_care", carrot, 0.55, -0.1, 0.035, 0.05, c, eye, wht)
    knife = _grp(sn + "_knife", c, (O.x - 2.05, O.y + 2.45, 1.08))
    _p(box(sn + "_kblade", (0.35, 0.02, 0.12), (0, 0, 0.06), M("ck_blade", (0.9, 0.9, 0.92), 0.15, metal=0.9), c, 0.005), knife)
    _p(box(sn + "_khand", (0.16, 0.04, 0.05), (0.25, 0, 0.04), M("ck_kh", (0.2, 0.15, 0.1), 0.6), c, 0.01), knife)
    # big pepper shaker (right)
    shk = _grp(sn + "_shaker", c, (O.x + 2.3, O.y + 2.5, 0.98))
    _p(cyl(sn + "_shb", 0.13, 0.42, (0, 0, 0.21), M("ck_glass", (0.85, 0.9, 0.95), 0.08, coat=0.9), c, 20), shk)
    _p(cyl(sn + "_shp", 0.1, 0.3, (0, 0, 0.16), M("ck_pep", (0.12, 0.1, 0.08), 0.8), c, 20), shk)
    _p(sph(sn + "_shcap", 0.135, (0, 0, 0.44), M("ck_cap", (0.85, 0.85, 0.88), 0.2, metal=0.9), c, scale=(1, 1, 0.6), seg=16), shk)
    # veggie friends (counter, sides)
    veg = []
    tomm = M("ck_tom", (0.95, 0.1, 0.08), 0.25, coat=0.6); potm2 = M("ck_potato", (0.75, 0.55, 0.3), 0.8, bump=0.3); oni = M("ck_onion", (0.75, 0.4, 0.75), 0.4, coat=0.3)
    pea = M("ck_pea", (0.35, 0.8, 0.25), 0.5)
    for nm, x, mat, sc in (("tomv", -3.5, tomm, (1, 1, 0.85)), ("potato", -1.4, potm2, (1.3, 0.9, 0.8)), ("onion", 1.4, oni, (1, 1, 1.1)), ("peas", 3.5, pea, (2.0, 0.7, 0.6))):
        g = _grp(sn + "_" + nm, c, (O.x + x, O.y + 2.55, 0.98))
        _p(sph(sn + f"_{nm}b", 0.2, (0, 0, 0.2), mat, c, scale=sc, seg=18), g)
        if nm == "peas":
            for k in range(3): _p(sph(sn + f"_pea{k}", 0.08, ((k - 1) * 0.16, -0.08, 0.22), pea, c, seg=10), g)
        if nm == "onion":
            bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.06, radius2=0.0, depth=0.16, location=(0, 0, 0.48))
            o = bpy.context.active_object; o.name = sn + "_onit"
            for cc in list(o.users_collection): cc.objects.unlink(o)
            c.objects.link(o); o.data.materials.append(oni); o.parent = g
        if nm == "tomv": _p(sph(sn + "_tomvl", 0.06, (0, 0, 0.38), leaf, c, scale=(1.5, 1.5, 0.4), seg=8), g)
        _eyes(sn + f"_{nm}e", g, 0.26, -0.15 if nm != "peas" else -0.12, 0.04, 0.07, c, eye, wht)
        veg.append(g)
    # ---- roly poly tomato on the floor + little round table ----
    tom = _grp(sn + "_tomato", c, (O.x + 3.4, O.y - 1.4, 0.0))
    tb = _grp(sn + "_tomroll", c, (0, 0, 0.32), tom)
    _p(sph(sn + "_tomb", 0.32, (0, 0, 0), tomm, c, scale=(1, 1, 0.9), seg=24), tb)
    _p(sph(sn + "_toml", 0.1, (0, 0, 0.29), leaf, c, scale=(1.6, 1.6, 0.35), seg=10), tb)
    _eyes(sn + "_tome", tb, 0.08, -0.26, 0.06, 0.1, c, eye, wht)
    _p(sph(sn + "_tomsm", 0.05, (0, -0.3, -0.08), M("ck_smile", (0.25, 0.02, 0.02), 0.5), c, scale=(1.6, 0.6, 0.5), seg=10), tb)
    TX, TY = O.x - 3.6, O.y - 1.6
    tabm = M("ck_table", (0.98, 0.98, 0.95), 0.5); cloth = sets2.M_tiles("ck_cloth", (0.9, 0.15, 0.12), (1, 1, 1), (0.95, 0.95, 0.95), scale=3.0, rough=0.7)
    cyl(sn + "_tabtop", 0.7, 0.05, (TX, TY, 0.72), cloth, c, 32)
    cyl(sn + "_tabcl", 0.72, 0.35, (TX, TY, 0.56), cloth, c, 32)
    cyl(sn + "_tableg", 0.06, 0.7, (TX, TY, 0.35), tabm, c, 12)
    for k, (dx, dy) in enumerate([(-0.25, 0.1), (0.25, -0.05)]):
        g = _grp(sn + f"_bowl{k}", c, (TX + dx, TY + dy, 0.75))
        _p(sph(sn + f"_bowlb{k}", 0.16, (0, 0, 0.06), M(f"ck_bowl{k}", (1, 1, 1) if k else (0.4, 0.75, 1.0), 0.3, coat=0.6), c, scale=(1, 1, 0.5), seg=16), g)
    # chairs
    for k, dx in enumerate((-1.0, 1.0)):
        box(sn + f"_chs{k}", (0.45, 0.45, 0.05), (TX + dx, TY, 0.45), cab, c, 0.03)
        box(sn + f"_chb{k}", (0.45, 0.05, 0.5), (TX + dx, TY + 0.22, 0.7), cab, c, 0.03)
        for lx in (-0.18, 0.18):
            for ly in (-0.18, 0.18):
                cyl(sn + f"_chl{k}{lx}{ly}", 0.025, 0.45, (TX + dx + lx, TY + ly, 0.22), tabm, c, 8)
    # ---- copper pans on the back wall ----
    cop = M("ck_copper", (0.85, 0.45, 0.25), 0.25, metal=0.9)
    for k, (x, z, r) in enumerate([(-3.8, 2.4, 0.28), (-3.1, 2.3, 0.22), (3.1, 2.3, 0.22), (3.8, 2.4, 0.28)]):
        cyl(sn + f"_pan{k}", r, 0.05, (O.x + x, O.y + 3.18, z), cop, c, 24, rot=(math.radians(90), 0, 0))
        box(sn + f"_panh{k}", (0.05, 0.04, 0.35), (O.x + x, O.y + 3.18, z + r + 0.15), cop, c, 0.01)
    # windows with sky
    for k, x in enumerate((-1.8, 1.8)):
        box(sn + f"_win{k}", (1.2, 0.05, 0.85), (O.x + x, O.y + 3.22, 2.55), M("ck_win", (0.6, 0.85, 1.0), 0.1, emit=(0.6, 0.85, 1.0), emit_str=1.3), c, 0.03)
        box(sn + f"_winf{k}", (1.3, 0.04, 0.95), (O.x + x, O.y + 3.25, 2.55), M("ck_winf", (1, 1, 1), 0.5), c, 0.03)
    # ---- lights ----
    area(sn + "_key", (O.x + 1.5, O.y - 5.0, 3.0), (O.x, O.y - 0.4, 1.0), 420, 4.0, c, (1.0, 0.96, 0.9))
    area(sn + "_fill", (O.x - 3.5, O.y - 3.2, 2.6), (O.x, O.y - 0.4, 1.0), 220, 3.0, c, (0.95, 0.95, 1.0))
    area(sn + "_top", (O.x, O.y - 0.4, H - 0.1), (O.x, O.y - 0.4, 0), 280, 6.0, c, (1.0, 0.97, 0.92))
    area(sn + "_back", (O.x, O.y + 1.0, 3.3), (O.x, O.y + 3.2, 1.2), 160, 6.0, c, (1.0, 0.95, 0.88))
    SETS[sn] = dict(origin=O, coll=c, pot=pot, ladle=ladle, soup=soup, flame=flame, carrot=carrot, knife=knife, shaker=shk, veg=veg,
                    tomato=tom, tomroll=tb, table_xy=(TX, TY), bulbs=bulbs,
                    cams={"cook_wide": ((O.x, O.y - 6.6, 1.6), (O.x, O.y + 1.0, 1.3), 20),
                          "low_wide": ((O.x - 0.8, O.y - 5.6, 0.45), (O.x + 0.1, O.y + 1.0, 1.4), 18),
                          "high_wide": ((O.x + 0.3, O.y - 6.4, 3.2), (O.x, O.y + 0.4, 0.5), 20),
                          "insert:pot": ((O.x + 0.5, O.y + 0.4, 2.6), (O.x, O.y + 2.55, 1.6), 30),
                          "insert:carrot": ((O.x - 1.8, O.y + 0.6, 1.8), (O.x - 2.4, O.y + 2.5, 1.25), 30),
                          "insert:shaker": ((O.x + 1.7, O.y + 0.6, 1.8), (O.x + 2.3, O.y + 2.5, 1.25), 30),
                          "insert:table": ((O.x - 1.6, O.y - 0.3, 2.4), (TX + 0.2, TY - 0.1, 0.5), 26)})
    return SETS[sn]

sets2.build_cookshow = build_cookshow
