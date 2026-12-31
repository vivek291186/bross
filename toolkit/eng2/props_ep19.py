# ===== Episode 19 (PIRATE ISLAND TREASURE, multi-set long story) props: executed inside build9 =====
# Sets: grandma (garden) -> ship -> beach -> jungle -> beach -> grandma. Every prop position is relative to the set of the scene
# that is playing at that frame, so the same Zoomy / map / chest objects travel between sets.
import vfx, colorsys
from mathutils import Euler
SC = sorted(TL["scenes"], key=lambda s: s["t0"])
def set_at_t(t):
    cur = SC[0]
    for s in SC:
        if s["t0"] <= t + 1e-6: cur = s
    return cur["set"]
def set_at_f(f): return set_at_t((f - 1) / 24.0)
def ORG(setn): return SETS[setn]["origin"]
def Wf(f, x, y, z=0.0):
    O_ = ORG(set_at_f(f)); return Vector((O_.x + x, O_.y + y, z))
c = SETS["ship"]["coll"]
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
EV = sorted([e for e in TL["events"] if e["type"] == "prop"], key=lambda e: e["t"])
SCENE_F0 = sorted(F(s["t0"]) for s in SC)

# ---------------- Zoomy (pirate edition: little black tricorn hat) ----------------
body_m = sets2.M("zoomy19_body", (0.93, 0.94, 0.96), 0.25, coat=0.8)
top_m = sets2.M("zoomy19_top", (0.12, 0.13, 0.16), 0.2, coat=1.0)
bump_m = sets2.M("zoomy19_bump", (0.25, 0.25, 0.28), 0.5)
eye_m = sets2.M("zoomy19_eye", (1, 1, 1), 0.3, emit=(0.3, 0.7, 1.0), emit_str=4.0)
pupil_m = sets2.M("zoomy19_pupil", (0.02, 0.02, 0.03), 0.3)
hatblack = sets2.M("pir_black", (0.05, 0.05, 0.06), 0.5)
gold = sets2.M("pir_gold", (1.0, 0.75, 0.15), 0.25, metal=0.9)
zoomy = bpy.data.objects.new("zoomy19", None); c.objects.link(zoomy)
parts = [sets2.cyl("zoomy19_body", 0.19, 0.07, (0, 0, 0.045), body_m, c, 48, bevel=0.01),
         sets2.cyl("zoomy19_top", 0.15, 0.012, (0, 0, 0.083), top_m, c, 48, bevel=0.003),
         sets2.cyl("zoomy19_bumper", 0.195, 0.03, (0, 0, 0.03), bump_m, c, 48, bevel=0.004)]
for sx in (-1, 1):
    parts.append(sets2.sph(f"zoomy19_eye{sx}", 0.035, (sx * 0.06, -0.15, 0.085), eye_m, c, scale=(1, 0.6, 1), seg=16))
    parts.append(sets2.sph(f"zoomy19_pup{sx}", 0.016, (sx * 0.06, -0.172, 0.09), pupil_m, c, seg=10))
parts.append(sets2.cyl("zoomy19_led", 0.155, 0.006, (0, 0, 0.09), eye_m, c, 48, bevel=0))
parts.append(sets2.cyl("zoomy19_hatbrim", 0.11, 0.012, (0, 0.02, 0.1), hatblack, c, 24, bevel=0.002))
parts.append(sets2.sph("zoomy19_hatdome", 0.065, (0, 0.02, 0.12), hatblack, c, scale=(1, 1, 0.8), seg=16))
parts.append(sets2.box("zoomy19_hatband", (0.14, 0.004, 0.018), (0, -0.04, 0.115), gold, c, 0))
for p_ in parts: p_.parent = zoomy
ZK = {}
def zkey(f, x, y, yaw): ZK[int(f)] = (x, y, yaw)
def zpos(f):
    ks = sorted(k for k in ZK if k <= f)
    return ZK[ks[-1]] if ks else (0.3, -1.5, 0.0)
def heading(a, b): return math.atan2(-(b[0] - a[0]), (b[1] - a[1])) + math.pi
def path(f0, pts, dur, turbo):
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a, b) for a, b in seg]; tot = sum(lens) or 1
    n = max(2, int(dur * 24))
    for i in range(n + 1):
        u = i / n * tot; acc = 0
        for (a, b), L_ in zip(seg, lens):
            if acc + L_ >= u or (a, b) == seg[-1]:
                k = min(1, (u - acc) / L_ if L_ else 0)
                zkey(f0 + i, a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, heading(a, b) + (0.18 * math.sin(i * 1.3) if turbo else 0))
                break
            acc += L_
EYE = {"blue": (0.3, 0.7, 1.0), "red": (1.0, 0.1, 0.1), "green": (0.2, 1.0, 0.35), "orange": (1.0, 0.5, 0.05)}
ec = eye_m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"]
ec.default_value = (*EYE["blue"], 1); ec.keyframe_insert("default_value", frame=1)

# ---------------- pirate hats (bone-parented; Aarav = big captain hat with gold star) ----------------
HATCOL = {"vanu": (0.75, 0.08, 0.15), "aarav": (0.04, 0.04, 0.05), "vihaan": (0.10, 0.30, 0.75), "himank": (0.35, 0.20, 0.08), "buddy": (0.10, 0.45, 0.20)}
HATS = []
for i, k in enumerate(KIDS):
    arm = CH[k]["arm"]; hb = [b for b in arm.data.bones if b.name.endswith(":Head")][0]
    h = bpy.data.objects.new(f"hat19_{k}", None); c.objects.link(h)
    hm = sets2.M(f"hat19m_{k}", HATCOL[k], 0.55, coat=0.3)
    s_ = 1.25 if k == "aarav" else 1.0
    brim = sets2.cyl(f"hat19_brim_{k}", 0.13 * s_, 0.014, (0, 0, -0.085), hm, c, 28, bevel=0.003); brim.parent = h
    brim.scale = (1.0, 0.82, 1.0)
    dome = sets2.sph(f"hat19_dome_{k}", 0.085 * s_, (0, 0, -0.07), hm, c, scale=(1.0, 0.95, 0.85), seg=18); dome.parent = h
    band = sets2.cyl(f"hat19_band_{k}", 0.086 * s_, 0.022, (0, 0, -0.07), gold if k == "aarav" else sets2.M("pir_band", (0.95, 0.9, 0.8), 0.6), c, 28, bevel=0); band.parent = h
    if k == "aarav":
        st = sets2.sph(f"hat19_star_{k}", 0.03, (0, -0.105, -0.03), gold, c, scale=(1, 0.3, 1), seg=10); st.parent = h
    h.parent = arm; h.parent_type = "BONE"; h.parent_bone = hb.name
    h.rotation_euler = (math.radians(-90), 0, 0); h.location = (0, 0.02, 0.0)
    HATS.append(h); key_vis(h, 1, False)

# ---------------- treasure map (parchment + red X + dashed trail) ----------------
paper = sets2.M("map19_paper", (0.93, 0.84, 0.62), 0.85, bump=0.3, bump_scale=40)
ink = sets2.M("map19_ink", (0.45, 0.25, 0.10), 0.7); red = sets2.M("map19_red", (0.85, 0.08, 0.08), 0.5)
MAP = bpy.data.objects.new("map19", None); c.objects.link(MAP)
sets2.box("map19_sheet", (0.55, 0.40, 0.006), (0, 0, 0.003), paper, c, 0.002).parent = MAP
for sx in (-1, 1):
    sets2.cyl(f"map19_roll{sx}", 0.018, 0.40, (sx * 0.28, 0, 0.018), paper, c, 12, rot=(math.radians(90), 0, 0)).parent = MAP
for a_ in (45, -45):
    sets2.box(f"map19_x{a_}", (0.12, 0.022, 0.004), (0.15, 0.08, 0.008), red, c, 0, rot=(0, 0, math.radians(a_))).parent = MAP
for j in range(7):
    sets2.box(f"map19_dash{j}", (0.035, 0.01, 0.003), (-0.2 + j * 0.05, -0.1 + 0.025 * j, 0.007), ink, c, 0, rot=(0, 0, 0.5)).parent = MAP
sets2.sph("map19_island", 0.07, (0.12, 0.06, 0.006), sets2.M("map19_isl", (0.45, 0.65, 0.3), 0.8), c, scale=(1.4, 1, 0.05), seg=12).parent = MAP
key_vis(MAP, 1, False)
MAPPOS = {}   # frame -> (x, y, z, set)   (resolved at the end)

# ---------------- treasure chest (lid hinge, gold coins, glow) ----------------
wood = sets2.M_wood("chest19_wood", (0.55, 0.30, 0.12), (0.40, 0.20, 0.08), rough=0.5, scale=3.0, coat=0.3)
CH19 = bpy.data.objects.new("chest19", None); c.objects.link(CH19)
sets2.box("chest19_body", (0.7, 0.45, 0.36), (0, 0, 0.18), wood, c, 0.02).parent = CH19
for x in (-0.3, 0.3): sets2.box(f"chest19_band{x}", (0.05, 0.47, 0.38), (x, 0, 0.18), gold, c, 0.005).parent = CH19
sets2.box("chest19_lock", (0.09, 0.03, 0.11), (0, -0.235, 0.3), gold, c, 0.01).parent = CH19
LID = bpy.data.objects.new("chest19_lidpiv", None); c.objects.link(LID); LID.parent = CH19; LID.location = (0, 0.225, 0.36)
lid = sets2.cyl("chest19_lid", 0.225, 0.7, (0, -0.225, 0.0), wood, c, 24, rot=(0, math.radians(90), 0)); lid.parent = LID; lid.scale = (1, 1, 1)
for x in (-0.3, 0.3): sets2.cyl(f"chest19_lidband{x}", 0.232, 0.05, (x, -0.225, 0.0), gold, c, 24, rot=(0, math.radians(90), 0)).parent = LID
coinm = sets2.M("coin19", (1.0, 0.78, 0.15), 0.2, metal=1.0, emit=(1.0, 0.7, 0.2), emit_str=0.6)
COINS = []
rc = random.Random(19)
for j in range(40):
    co = sets2.cyl(f"coin19_{j}", 0.03, 0.008, (rc.uniform(-0.28, 0.28), rc.uniform(-0.17, 0.17), 0.28 + rc.uniform(0, 0.1)), coinm, c, 16, bevel=0.001)
    co.rotation_euler = (rc.uniform(-0.6, 0.6), rc.uniform(-0.6, 0.6), 0); co.parent = CH19; COINS.append(co)
glow = bpy.data.objects.new("chest19_glow", bpy.data.lights.new("chest19_glow", "POINT")); c.objects.link(glow); glow.parent = CH19
glow.location = (0, 0, 0.55); glow.data.color = (1.0, 0.8, 0.35); glow.data.energy = 0; glow.data.shadow_soft_size = 0.3; glow.data.keyframe_insert("energy", frame=1)
key_vis(CH19, 1, False); LID.keyframe_insert("rotation_euler", frame=1)

# ---------------- crab (beach set) carries the map ----------------
CRAB = SETS["beach"]["crab"]
CRAB0 = CRAB.location.copy()
CRAB.keyframe_insert("location", frame=1); CRAB.keyframe_insert("rotation_euler", frame=1)
def crab_scuttle(f0, pts, dur, setn="beach"):
    O_ = ORG(setn); n = max(2, int(dur * 24))
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; lens = [math.dist(a, b) for a, b in seg]; tot = sum(lens) or 1
    for i in range(0, n + 1, 2):
        u = i / n * tot; acc = 0
        for (a, b), L_ in zip(seg, lens):
            if acc + L_ >= u or (a, b) == seg[-1]:
                k = min(1, (u - acc) / L_ if L_ else 0)
                x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k
                CRAB.location = (O_.x + x, O_.y + y, 0.0); CRAB.rotation_euler = (0, 0.12 * math.sin(i * 1.6), 0.15 * math.sin(i * 0.8))
                CRAB.keyframe_insert("location", frame=f0 + i); CRAB.keyframe_insert("rotation_euler", frame=f0 + i)
                break
            acc += L_
    return (pts[-1][0], pts[-1][1])

# ---------------- ship wheel / world (wave) / cannon ----------------
WHEEL = SETS["ship"]["wheel"]; WHEEL.keyframe_insert("rotation_euler", frame=1)
WORLD = SETS["ship"]["world"]
def wheel_spin(f, dur, turns):
    n = int(dur * 24); r0 = WHEEL.rotation_euler.y
    for i in range(0, n + 1, 2):
        u = i / n; WHEEL.rotation_euler.y = r0 + turns * 2 * math.pi * (0.5 - 0.5 * math.cos(math.pi * u)) * (1 if (f // 50) % 2 == 0 else -1)
        WHEEL.keyframe_insert("rotation_euler", frame=f + i, index=1)
def big_wave(f, dur, strong=True):
    n = int(dur * 24); fc_ = None
    for i in range(0, n + 1, 2):
        u = i / n; amp = (0.11 if strong else 0.04) * math.sin(math.pi * u) ** 0.6
        WORLD.rotation_euler = (0.018 * math.sin((f + i) / 61.0) + amp * 0.5 * math.sin(i / 5.0), 0.026 * math.sin((f + i) / 47.0) + amp * math.sin(i / 7.0), 0)
        WORLD.location.z = 0.1 * math.sin((f + i) / 37.0) + amp * 1.5 * math.sin(i / 6.0)
        WORLD.keyframe_insert("rotation_euler", frame=f + i); WORLD.keyframe_insert("location", frame=f + i, index=2)
    if strong:
        O_ = ORG("ship")
        vfx.emitter(f"wave19_spray{f}", (O_.x + 3.4, O_.y + 0.2, 0.9), c, 500, f + 4, f + 22, 34, (0.85, 0.95, 1.0), size=0.025, vel_obj=(-3.2, -0.4, 3.0), vel_rand=1.2, gravity=1.0, strength=1.8, radius=0.6)
        vfx.emitter(f"wave19_spray2{f}", (O_.x + 3.4, O_.y - 1.6, 0.9), c, 300, f + 8, f + 24, 30, (0.75, 0.9, 1.0), size=0.02, vel_obj=(-2.6, 0.3, 2.6), vel_rand=1.0, gravity=1.0, strength=1.6, radius=0.5)
BALC = [(0.95, 0.05, 0.15), (1.0, 0.75, 0.0), (0.02, 0.35, 1.0), (0.1, 0.8, 0.15), (0.75, 0.1, 0.95), (1.0, 0.4, 0.0)]

# ---------------- events ----------------
MAPF = []     # (frame, visible, x, y, z, parent_to_crab)
CHF = []      # (frame, x, y)
for e in EV:
    f = F(e["t"]); nm = e["name"]; a = e["action"]
    if nm == "zoomy":
        if a == "place": zkey(f, *e["at"], 0.0); zkey(f + 1, *e["at"], 0.0)
        elif a == "path": path(f, e["pts"], e["dur"], e.get("turbo", False))
        elif a == "spin":
            x_, y_, yw = zpos(f); n = int(e["dur"] * 24)
            for i in range(n + 1): zkey(f + i, x_ + 0.08 * math.sin(i / 8.0), y_ + 0.06 * math.cos(i / 11.0), yw + i * 0.3)
        elif a == "eyes":
            col_ = e["color"]
            if col_ == "rainbow":
                for i in range(0, 24 * 6, 3):
                    r_, g_, b_ = colorsys.hsv_to_rgb((i / 30.0) % 1, 1, 1); ec.default_value = (r_, g_, b_, 1); ec.keyframe_insert("default_value", frame=f + i)
                ec.default_value = (*EYE["blue"], 1); ec.keyframe_insert("default_value", frame=f + 24 * 6)
            else: ec.default_value = (*EYE[col_], 1); ec.keyframe_insert("default_value", frame=f)
    elif nm == "hats":
        for h in HATS: key_vis(h, f, a == "on")
        if a == "on":
            for i, k in enumerate(KIDS):
                hd = CH[k]["arm"].matrix_world.translation
                vfx.emitter(f"hatpop19_{k}", (hd.x, hd.y, 1.3), c, 40, f, f + 4, 20, BALC[i], size=0.012, vel_rand=1.0, gravity=0.2, strength=3.0, radius=0.1)
    elif nm == "map":
        if a == "hide": MAPF.append((f, False, 0, 0, 0, False))
        else: MAPF.append((f, True, e["at"][0], e["at"][1], e.get("z", 0.0), False))
    elif nm == "crab":
        if a == "grab":
            O_ = ORG("beach"); mx, my = MAPF[-1][2], MAPF[-1][3]
            crab_scuttle(f, [(CRAB0.x - O_.x, CRAB0.y - O_.y), (mx + 0.3, my)], 1.0)
            MAPF.append((f + 26, True, 0, 0, 0.3, True))
        elif a == "run": crab_scuttle(f, e["pts"], e["dur"])
        elif a == "trade":
            O_ = ORG("beach"); cx, cy = CRAB.location.x - O_.x, CRAB.location.y - O_.y
            for i in range(0, 25, 3):
                CRAB.rotation_euler = (0, 0, 0.4 * math.sin(i)); CRAB.keyframe_insert("rotation_euler", frame=f + i)
            MAPF.append((f + 12, True, cx - 0.45, cy - 0.15, 0.0, False))
            vfx.emitter(f"crab19_heart{f}", (O_.x + cx, O_.y + cy, 0.5), c, 30, f + 4, f + 14, 30, (1.0, 0.3, 0.5), size=0.02, vel_obj=(0, 0, 1.2), vel_rand=0.4, gravity=-0.1, strength=3.0, radius=0.08)
            crab_scuttle(f + 30, [(cx, cy), (cx + 1.6, cy + 1.4)], 2.5)
    elif nm == "chest":
        if a == "hide": key_vis(CH19, f, False)
        elif a in ("place", "rise"):
            x_, y_ = e["at"]; p_ = Wf(f, x_, y_, 0.0)
            CH19.location = p_ if a == "place" else p_ - Vector((0, 0, 0.5)); CH19.keyframe_insert("location", frame=f)
            key_vis(CH19, f, True)
            LID.rotation_euler = (0, 0, 0); LID.keyframe_insert("rotation_euler", frame=f)
            glow.data.energy = 0; glow.data.keyframe_insert("energy", frame=f)
            if a == "rise":
                CH19.location = p_; CH19.keyframe_insert("location", frame=f + 18)
                vfx.emitter(f"chestdust19_{f}", tuple(p_ + Vector((0, 0, 0.1))), c, 160, f, f + 16, 40, (0.55, 0.42, 0.28), size=0.03, vel_rand=1.2, gravity=0.3, strength=2.0, radius=0.35)
            CHF.append((f, x_, y_))
        elif a == "open":
            LID.keyframe_insert("rotation_euler", frame=f)
            LID.rotation_euler = (math.radians(-105), 0, 0); LID.keyframe_insert("rotation_euler", frame=f + 14)
            glow.data.keyframe_insert("energy", frame=f); glow.data.energy = 60; glow.data.keyframe_insert("energy", frame=f + 14)
            p_ = CH19.location
            vfx.emitter(f"chestgold19_{f}", (p_.x, p_.y, p_.z + 0.4), c, 220, f + 10, f + 30, 40, (1.0, 0.8, 0.25), size=0.02, vel_obj=(0, 0, 2.2), vel_rand=1.4, gravity=0.8, strength=4.0, radius=0.2)
        elif a == "sparkle":
            p_ = CH19.location; n = int(e["dur"] * 24)
            vfx.emitter(f"chestspark19_{f}", (p_.x, p_.y, p_.z + 0.45), c, 200, f, f + n, 30, (1.0, 0.85, 0.35), size=0.012, vel_obj=(0, 0, 0.9), vel_rand=0.6, gravity=-0.05, strength=5.0, radius=0.25)
    elif nm == "dig":
        x_, y_ = e["at"]; p_ = Wf(f, x_, y_, 0.05); n = int(e["dur"] * 24)
        vfx.emitter(f"dig19_{f}", tuple(p_), c, 260, f, f + n, 30, (0.5, 0.36, 0.22), size=0.03, vel_obj=(0, 0, 1.6), vel_rand=1.1, gravity=0.9, strength=1.6, radius=0.15)
    elif nm == "wheel": wheel_spin(f, e["dur"], e.get("turns", 1.0))
    elif nm == "wave":
        big_wave(f, e["dur"], strong=(a == "hit"))
    elif nm == "cannon":
        O_ = ORG("ship"); cx, cy = SETS["ship"]["cannon"]
        mouth = (cx + 0.68, cy, 0.66)
        vfx.emitter(f"cannonsmoke19_{f}", mouth, c, 120, f, f + 8, 50, (0.85, 0.85, 0.88), size=0.05, vel_obj=(1.6, 0, 1.0), vel_rand=0.6, gravity=-0.1, damp=0.2, strength=0.8, radius=0.08)
        for j, col_ in enumerate(BALC):
            vfx.emitter(f"cannonconf19_{f}_{j}", mouth, c, 80, f + 1, f + 5, 70, col_, size=0.022, vel_obj=(2.2, 0, 3.4), vel_rand=1.6, gravity=0.5, damp=0.2, strength=3.0, radius=0.1)

# ---- resolve the map's per-frame position (world coords follow the scene's set; crab-carried while stolen) ----
MAP.keyframe_insert("location", frame=1)
carried = None
for i, (f, vis, x_, y_, z_, oncrab) in enumerate(MAPF):
    key_vis(MAP, f, vis)
    if not vis: continue
    if oncrab:
        # follow the crab for the next ~10 s (baked)
        for ff in range(f, f + 24 * 12, 2):
            if any(g[0] > f and g[0] <= ff for g in MAPF[i + 1:]): break
            bpy.context.scene.frame_set(ff)
            p_ = CRAB.matrix_world.translation
            MAP.location = (p_.x, p_.y, 0.32); MAP.rotation_euler = (0.25, 0, CRAB.rotation_euler.z); MAP.keyframe_insert("location", frame=ff); MAP.keyframe_insert("rotation_euler", frame=ff)
    else:
        MAP.location = Wf(f, x_, y_, z_ + 0.0); MAP.rotation_euler = (0, 0, 0.2)
        MAP.keyframe_insert("location", frame=f); MAP.keyframe_insert("rotation_euler", frame=f)
        if i + 1 < len(MAPF):
            MAP.keyframe_insert("location", frame=max(f, MAPF[i + 1][0] - 1)); MAP.keyframe_insert("rotation_euler", frame=max(f, MAPF[i + 1][0] - 1))
for ad_ in [MAP.animation_data]:
    if ad_ and ad_.action:
        for fc in ad_.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT" if "location" not in fc.data_path else "LINEAR"

# ---- bake Zoomy into world space per scene-set ----
for fz in sorted(ZK):
    x_, y_, yw = ZK[fz]; zoomy.location = Wf(fz, x_, y_, 0.0); zoomy.rotation_euler = (0, 0, yw)
    zoomy.keyframe_insert("location", frame=fz); zoomy.keyframe_insert("rotation_euler", frame=fz)
if zoomy.animation_data and zoomy.animation_data.action:
    for fc in zoomy.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
# hard cut between sets: duplicate the key at each scene start as CONSTANT jump
for f0 in SCENE_F0[1:]:
    if f0 - 1 in ZK or True:
        x_, y_, yw = zpos(f0 - 1); zoomy.location = Wf(f0 - 1, x_, y_, 0.0); zoomy.keyframe_insert("location", frame=f0 - 1)

# ---- insert cams that follow props (registered on every set used) ----
def _zcam(f0, f1, dist=0.85, h=0.36, lens=30):
    x_, y_, yw = zpos(f0 + 2); p = Wf(f0 + 2, x_ + 0.15, y_ - dist, h); t = Wf(f0 + 2, x_, y_, 0.1)
    return (tuple(p), tuple(t), lens)
def _mapcam(f0, f1):
    bpy.context.scene.frame_set(f0 + 2); p_ = MAP.matrix_world.translation
    return ((p_.x + 0.25, p_.y - 0.75, p_.z + 0.75), (p_.x, p_.y, p_.z + 0.02), 34)
def _chestcam(f0, f1):
    bpy.context.scene.frame_set(f0 + 2); p_ = CH19.matrix_world.translation
    return ((p_.x + 0.5, p_.y - 1.4, p_.z + 0.85), (p_.x, p_.y, p_.z + 0.3), 34)
for sn_ in set(s["set"] for s in SC):
    SETS[sn_]["cams"]["insert:zoomy"] = lambda f0, f1: _zcam(f0, f1)
    SETS[sn_]["cams"]["insert:map"] = _mapcam
    SETS[sn_]["cams"]["insert:chest"] = _chestcam
for ob in list(bpy.data.objects) + list(bpy.data.lights) + list(bpy.data.materials):
    for ad_ in [getattr(ob, "animation_data", None), ob.node_tree.animation_data if getattr(ob, "node_tree", None) else None]:
        if ad_ and ad_.action:
            for fc in ad_.action.fcurves:
                if "hide" in fc.data_path or "Emission" in fc.data_path or "inputs" in fc.data_path:
                    for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
print("props_ep19 ok: zoomy keys", len(ZK), "map keys", len(MAPF))
