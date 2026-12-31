# Story 1 (टिमटिम तारा, Didi story, balcony at night): a little star with a cute face falls from the sky (trail) into a rose
# bush on the balcony, sobs (tiny tears), rides a red kite up past the clouds, the string runs short, Mummy-star lowers a rope
# of light, Timtim climbs it home with a "ting!" sparkle, and then twinkles brightest in the sky.
import json, bmesh
_TLS = json.load(open("/mnt/user-data/outputs/story1/timeline.json"))
OFF1 = _TLS.get("off", 0.0)
def T(t): return F(t + OFF1)          # speech-file seconds -> frame
S = SETS["balcony_night"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def lerp(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
END_S1 = F(_TLS["total"]) + 2

# ---------------- star mesh helper ----------------
def star_mesh(name, r_out, r_in, depth, mat):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5; r = r_out if i % 2 == 0 else r_in
        pts.append((r * math.cos(a), 0.0, r * math.sin(a)))
    front = [bm.verts.new((x, -depth / 2, z)) for x, _, z in pts]; back = [bm.verts.new((x, depth / 2, z)) for x, _, z in pts]
    cf = bm.verts.new((0, -depth, 0)); cb = bm.verts.new((0, depth, 0))    # puffy centre
    for i in range(10):
        j = (i + 1) % 10
        bm.faces.new((cf, front[i], front[j])); bm.faces.new((cb, back[j], back[i])); bm.faces.new((front[i], back[i], back[j], front[j]))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); pc.objects.link(o); me.materials.append(mat)
    for p in me.polygons: p.use_smooth = False
    bv = o.modifiers.new("bv", "BEVEL"); bv.width = r_out * 0.06; bv.segments = 2
    return o
def make_star(name, size, emit, face=True):
    g = bpy.data.objects.new(name, None); pc.objects.link(g)
    m = sets2.M(name + "_m", (1.0, 0.85, 0.25), 0.4, emit=(1.0, 0.82, 0.3), emit_str=emit)
    body = star_mesh(name + "_b", 0.22 * size, 0.10 * size, 0.07 * size, m); body.parent = g
    if face:
        ink = sets2.M("st1_ink", (0.05, 0.03, 0.02), 0.4)
        for s_ in (-1, 1):
            sets2.sph(f"{name}_eye{s_}", 0.022 * size, (s_ * 0.045 * size, -0.05 * size, 0.02 * size), ink, pc, seg=10, scale=(1, 0.5, 1.25)).parent = g
            sets2.sph(f"{name}_hl{s_}", 0.007 * size, (s_ * 0.045 * size + 0.007 * size, -0.062 * size, 0.035 * size), sets2.M("st1_hl", (1, 1, 1), 0.3, emit=(1, 1, 1), emit_str=4), pc, seg=6).parent = g
            sets2.sph(f"{name}_ck{s_}", 0.02 * size, (s_ * 0.085 * size, -0.045 * size, -0.03 * size), sets2.M("st1_ck", (1.0, 0.45, 0.45), 0.5, emit=(1, 0.4, 0.4), emit_str=1.5), pc, seg=8, scale=(1, 0.3, 0.7)).parent = g
        sm = sets2.cyl(name + "_smile", 0.03 * size, 0.008 * size, (0, -0.055 * size, -0.035 * size), ink, pc, 12, rot=(math.radians(90), 0, 0)); sm.parent = g; sm.scale = (1, 0.45, 1)
    L = bpy.data.lights.new(name + "_L", "POINT"); L.energy = 25 * size; L.color = (1.0, 0.85, 0.45); L.shadow_soft_size = 0.2
    lo = bpy.data.objects.new(name + "_L", L); pc.objects.link(lo); lo.parent = g; lo.location = (0, -0.15 * size, 0)
    return g

# ---------------- rose bush on the balcony ----------------
BX, BY = O.x + 1.8, O.y + 1.15
leafm = sets2.M("rose1_leaf", (0.12, 0.42, 0.14), 0.7, bump=0.3, bump_scale=60)
rosem = sets2.M("rose1_red", (0.85, 0.06, 0.12), 0.45, coat=0.3)
potm = sets2.M("rose1_pot", (0.62, 0.30, 0.16), 0.8)
sets2.cyl("rose1_pot", 0.2, 0.28, (BX, BY, 0.14), potm, pc, 24)
rnd1 = random.Random(11)
for i in range(16):
    a = rnd1.uniform(0, 2 * math.pi); r = rnd1.uniform(0.0, 0.2); z = rnd1.uniform(0.35, 0.72)
    sets2.sph(f"rose1_lf{i}", rnd1.uniform(0.1, 0.15), (BX + r * math.cos(a), BY + r * math.sin(a) * 0.8, z), leafm, pc, seg=10, scale=(1, 1, 0.8))
for i in range(7):
    a = i / 7 * 2 * math.pi + 0.3; z = 0.55 + 0.14 * math.sin(i * 1.7)
    sets2.sph(f"rose1_rs{i}", 0.05, (BX + 0.2 * math.cos(a), BY - 0.05 + 0.17 * math.sin(a), z), rosem, pc, seg=12, scale=(1, 1, 0.8))
NEST = (BX - 0.05, BY - 0.24, 0.62)     # where Timtim gets stuck (front of the bush, facing the room)

# ---------------- Timtim: fall -> stuck -> sob -> kite -> rope -> home ----------------
TIM = make_star("tim1", 1.0, 9.0)
key_vis(TIM, 1, False)
f_fall0, f_land, f_stuck = T(12.10), T(15.9), T(17.5)
P0 = (O.x + 9.0, O.y + 40.0, 18.0); P1 = (O.x + 4.0, O.y + 12.0, 6.0)
key_vis(TIM, f_fall0, True)
for f in range(f_fall0, f_land + 1, 2):
    u = (f - f_fall0) / (f_land - f_fall0); u2 = u * u
    p = lerp(lerp(P0, P1, u), lerp(P1, NEST, u), u)       # quadratic bezier, accelerating
    TIM.location = p; TIM.rotation_euler = (0, 0, 0); TIM.rotation_euler[1] = u * 9.0
    TIM.keyframe_insert("location", frame=f); TIM.keyframe_insert("rotation_euler", frame=f)
trail = vfx.emitter("tim1_trail", P0, pc, 900, f_fall0, f_land, 22, (1.0, 0.85, 0.4), size=0.03, vel_rand=0.15, gravity=0.0, strength=12.0, radius=0.05)
for f in range(f_fall0, f_land + 1, 2):
    trail.location = TIM.location if False else lerp(lerp(P0, P1, (f - f_fall0) / (f_land - f_fall0)), lerp(P1, NEST, (f - f_fall0) / (f_land - f_fall0)), (f - f_fall0) / (f_land - f_fall0))
    trail.keyframe_insert("location", frame=f)
# landing bump + leaf rustle
TIM.location = NEST; TIM.rotation_euler = (0, 0.25, 0); TIM.keyframe_insert("location", frame=f_land + 4); TIM.keyframe_insert("rotation_euler", frame=f_land + 4)
vfx.emitter("tim1_land", NEST, pc, 120, f_land, f_land + 5, 26, (1.0, 0.9, 0.5), size=0.02, vel_rand=1.2, gravity=0.3, strength=10.0, radius=0.1)
vfx.emitter("rose1_leaves", (BX, BY, 0.7), pc, 40, f_land, f_land + 6, 40, (0.2, 0.6, 0.2), size=0.025, vel_obj=(0, 0, 1.0), vel_rand=1.0, gravity=0.6, strength=0.2, radius=0.15)
# stuck: little wiggle, sobbing shiver + tears (21.3 - 27.6)
for f in range(f_land + 6, T(35.9), 3):
    sob = T(21.3) <= f <= T(27.6)
    w = 0.12 * math.sin(f * (1.3 if sob else 0.25)) if sob else 0.06 * math.sin(f * 0.25)
    TIM.rotation_euler = (0, 0.25 + w, 0); TIM.keyframe_insert("rotation_euler", frame=f)
    TIM.location = (NEST[0], NEST[1], NEST[2] + (0.01 * math.sin(f * 1.6) if sob else 0)); TIM.keyframe_insert("location", frame=f)
for s_ in (-1, 1):
    vfx.emitter(f"tim1_tear{s_}", (NEST[0] + s_ * 0.045, NEST[1] - 0.06, NEST[2] - 0.0), pc, 26, T(21.4), T(27.4), 18, (0.45, 0.75, 1.0), size=0.012, vel_obj=(0, 0, -0.3), vel_rand=0.1, gravity=0.8, strength=3.0, radius=0.005)

# ---------------- kite ----------------
KX0 = (O.x + 0.3, O.y + 3.0, 1.4)                 # just beyond the railing, low
KMID = (O.x + 3.0, O.y + 13.0, 5.8)
KEND = (O.x + 5.5, O.y + 24.0, 10.8)                # string runs out here
KITE = bpy.data.objects.new("kite1", None); pc.objects.link(KITE)
km = sets2.M("kite1_m", (0.92, 0.08, 0.1), 0.5, emit=(0.9, 0.1, 0.1), emit_str=0.6)
kme = bpy.data.meshes.new("kite1_mesh"); kme.from_pydata([(0, 0, 0.42), (0.28, 0, 0.08), (0, 0, -0.38), (-0.28, 0, 0.08)], [], [(0, 1, 2, 3)])
ko = bpy.data.objects.new("kite1_body", kme); pc.objects.link(ko); kme.materials.append(km); ko.parent = KITE
sol = ko.modifiers.new("so", "SOLIDIFY"); sol.thickness = 0.015
stick = sets2.M("kite1_stick", (0.85, 0.7, 0.45), 0.6)
sets2.cyl("kite1_sv", 0.008, 0.8, (0, -0.01, 0.02), stick, pc, 6).parent = KITE
sets2.cyl("kite1_sh", 0.008, 0.56, (0, -0.01, 0.08), stick, pc, 6, rot=(0, math.radians(90), 0)).parent = KITE
bowc = [(1, 0.85, 0.1), (0.2, 0.6, 1.0), (0.2, 0.9, 0.3)]
for i in range(5):
    sets2.sph(f"kite1_bow{i}", 0.035, (0.03 * math.sin(i * 1.3), 0, -0.46 - i * 0.13), sets2.M(f"kite1_bow{i % 3}", bowc[i % 3], 0.5, emit=bowc[i % 3], emit_str=0.8), pc, seg=8, scale=(1.6, 0.4, 0.7)).parent = KITE
key_vis(KITE, 1, False)
fk0, fk_up, fk_mid, fk_end = T(35.9), T(39.5), T(42.4), T(45.6)
key_vis(KITE, fk0, True)
def kite_pos(f):
    if f < fk_up: return lerp(KX0, (KX0[0], KX0[1], KX0[2] + 0.15), ease((f - fk0) / (fk_up - fk0)))
    if f < fk_mid: return lerp((KX0[0], KX0[1], KX0[2] + 0.15), KMID, ease((f - fk_up) / (fk_mid - fk_up)))
    if f < fk_end: return lerp(KMID, KEND, ease((f - fk_mid) / (fk_end - fk_mid)))
    return (KEND[0], KEND[1], KEND[2] + 0.12 * math.sin(f * 0.15))
for f in range(fk0, T(66.0), 2):
    p = kite_pos(f); KITE.location = p
    KITE.rotation_euler = (math.radians(-12) + 0.08 * math.sin(f * 0.21), 0.12 * math.sin(f * 0.17), math.radians(-10))
    KITE.keyframe_insert("location", frame=f); KITE.keyframe_insert("rotation_euler", frame=f)
    if f < T(53.8):                                  # Timtim rides on the kite's face
        TIM.location = (p[0] + 0.0, p[1] - 0.05, p[2] + 0.12); TIM.rotation_euler = (0, 0.15 * math.sin(f * 0.2), 0)
        if f >= T(36.3): TIM.keyframe_insert("location", frame=f); TIM.keyframe_insert("rotation_euler", frame=f)
key_vis(KITE, T(66.0), False)
# hop from bush to kite (36.0 -> 36.3)
TIM.location = NEST; TIM.keyframe_insert("location", frame=T(35.9))
vfx.emitter("kite1_wind", (KX0[0] - 0.5, KX0[1] - 0.3, KX0[2]), pc, 160, T(39.5), T(41.0), 30, (0.8, 0.9, 1.0), size=0.015, vel_obj=(0.6, 2.5, 1.2), vel_rand=0.3, gravity=0.0, strength=3.0, radius=0.4)
# string: thin cylinder stretched from the railing hand point to the kite, re-aimed every 2 frames
ANCH = Vector((O.x + 0.0, O.y + 1.62, 1.05))
strm = sets2.M("kite1_str", (0.95, 0.95, 0.95), 0.4, emit=(1, 1, 1), emit_str=0.5)
STR = sets2.cyl("kite1_string", 0.004, 1.0, (0, 0, 0), strm, pc, 6, bevel=0)
STR.rotation_mode = "QUATERNION"
key_vis(STR, 1, False); key_vis(STR, fk0, True); key_vis(STR, T(66.0), False)
for f in range(fk0, T(66.0), 2):
    tip = Vector(kite_pos(f)) + Vector((0, 0, -0.05)); d = tip - ANCH
    STR.location = (ANCH + tip) / 2; STR.scale = (1, 1, d.length)
    STR.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    STR.keyframe_insert("location", frame=f); STR.keyframe_insert("scale", frame=f); STR.keyframe_insert("rotation_quaternion", frame=f)
# "string ran short": a little tug shake 46.3-48.5
# clouds the kite flies past
cldm = sets2.M("cloud1_m", (0.55, 0.6, 0.85), 0.9, emit=(0.35, 0.4, 0.65), emit_str=0.6)
for ci, (cx, cy, cz, s) in enumerate([(O.x + 3.8, O.y + 17.0, 7.6, 1.0), (O.x + 1.2, O.y + 19.0, 8.6, 0.8), (O.x + 7.5, O.y + 30.0, 13.0, 1.3), (O.x + 9.5, O.y + 26.0, 9.0, 0.9)]):
    for j in range(5):
        sets2.sph(f"cloud1_{ci}_{j}", s * (0.9 if j == 2 else 0.6), (cx + (j - 2) * 0.75 * s, cy + 0.2 * (j % 2), cz + (0.35 * s if j == 2 else 0.0)), cldm, pc, seg=14, scale=(1.2, 0.8, 0.75))

# ---------------- Mummy-star, the rope of light, home ----------------
MUM = make_star("mum1", 7.0, 6.0)
MPOS = (O.x + 10.3, O.y + 40.9, 18.5)
MUM.location = MPOS; key_vis(MUM, 1, False)
fm0 = T(49.45)
key_vis(MUM, fm0, True)
MUM.scale = (0.2, 0.2, 0.2); MUM.keyframe_insert("scale", frame=fm0)
MUM.scale = (1.15, 1.15, 1.15); MUM.keyframe_insert("scale", frame=fm0 + 10)
MUM.scale = (1, 1, 1); MUM.keyframe_insert("scale", frame=fm0 + 16)
vfx.flash("mum1_flash", MPOS, pc, fm0, 40000, (1.0, 0.85, 0.5), dur=20)
vfx.emitter("mum1_glow", MPOS, pc, 300, fm0, fm0 + 30, 40, (1.0, 0.9, 0.55), size=0.12, vel_rand=2.0, gravity=0.0, strength=10.0, radius=1.2)
ROPE = sets2.cyl("rope1", 0.05, 1.0, (0, 0, 0), sets2.M("rope1_m", (1, 0.95, 0.7), 0.3, emit=(1.0, 0.9, 0.55), emit_str=14.0), pc, 10, bevel=0)
ROPE.rotation_mode = "QUATERNION"
fr0, fr1 = T(51.2), T(52.9)
key_vis(ROPE, 1, False); key_vis(ROPE, fr0, True); key_vis(ROPE, T(60.6), False)
ktop = Vector(KEND) + Vector((0, -0.05, 0.25))
for f in range(fr0, T(60.6), 2):
    u = ease((f - fr0) / (fr1 - fr0)) if f < fr1 else 1.0
    if f > T(59.6): u = 1.0 - ease((f - T(59.6)) / 24.0) * 0.999
    top = Vector(MPOS) + Vector((0, 0, -1.2)); bot = top.lerp(ktop, max(u, 0.001)); d = bot - top
    ROPE.location = (top + bot) / 2; ROPE.scale = (1, 1, max(d.length, 0.01)); ROPE.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    ROPE.keyframe_insert("location", frame=f); ROPE.keyframe_insert("scale", frame=f); ROPE.keyframe_insert("rotation_quaternion", frame=f)
# grab (53.8): Timtim hops up onto the rope end; ting (56.6): sparkle burst; climbs/zooms up the rope to Mummy by 59.5
fg, ft, fh = T(53.8), T(56.7), T(59.5)
p_ride = Vector(KEND) + Vector((0, -0.05, 0.12)); p_grab = ktop + Vector((0, -0.08, 0.05))
for f in range(fg, fh + 1, 2):
    if f < fg + 12: p = p_ride.lerp(p_grab, ease((f - fg) / 12))
    elif f < ft: p = p_grab + Vector((0, 0, 0.04 * math.sin(f * 0.6)))
    else: p = p_grab.lerp(Vector(MPOS) + Vector((-1.9, -0.3, 0.6)), ease((f - ft) / (fh - ft)))
    TIM.location = p; TIM.rotation_euler = (0, 0.2 * math.sin(f * 0.3), 0)
    TIM.keyframe_insert("location", frame=f); TIM.keyframe_insert("rotation_euler", frame=f)
vfx.emitter("ting1", tuple(p_grab), pc, 500, ft, ft + 6, 30, (1.0, 0.95, 0.6), size=0.05, vel_rand=2.5, gravity=0.0, strength=14.0, radius=0.2)
tr2 = vfx.emitter("tim1_trail2", tuple(p_grab), pc, 400, ft + 2, fh, 18, (1.0, 0.85, 0.4), size=0.06, vel_rand=0.2, gravity=0.0, strength=12.0, radius=0.1)
for f in range(ft, fh + 1, 2):
    tr2.location = p_grab.lerp(Vector(MPOS) + Vector((-1.9, -0.3, 0.6)), ease((f - ft) / (fh - ft))); tr2.keyframe_insert("location", frame=f)
# home: Timtim grows to sky size next to Mummy and twinkles brightest (62.2 - 66), then a gentle twinkle to the end
HOME = Vector(MPOS) + Vector((-1.9, -0.3, 0.6))
TIM.scale = (1, 1, 1); TIM.keyframe_insert("scale", frame=fh)
TIM.scale = (4.5, 4.5, 4.5); TIM.keyframe_insert("scale", frame=fh + 18)
for f in range(fh + 20, END_S1, 6):
    k = 1.0 + (0.25 if T(62.1) <= f <= T(66.0) else 0.08) * math.sin(f * 0.5)
    TIM.scale = (4.5 * k, 4.5 * k, 4.5 * k); TIM.keyframe_insert("scale", frame=f)
    TIM.location = HOME; TIM.keyframe_insert("location", frame=f)
for j, f0 in enumerate((T(62.2), T(63.6), T(65.0))):
    vfx.emitter(f"twinkle1_{j}", tuple(HOME), pc, 120, f0, f0 + 6, 26, (1.0, 0.95, 0.7), size=0.15, vel_rand=2.0, gravity=0.0, strength=14.0, radius=0.6)
# the kids' rooftop sky gets a few extra twinkles while they count stars (8.6 - 10.5)
for j in range(4):
    vfx.emitter(f"skytw1_{j}", (O.x + 4 + j * 4.0, O.y + 60, 16 + 3 * j), pc, 20, T(8.6) + j * 8, T(8.6) + j * 8 + 4, 20, (1, 1, 0.9), size=0.25, vel_rand=0.3, gravity=0.0, strength=20.0, radius=0.3)

# ---------------- cameras (all inserts sit behind the kids' line, y > O.y-0.8) ----------------
S["cams"]["insert:fall"] = ((O.x - 1.2, O.y - 0.3, 1.0), (O.x + 3.0, O.y + 6.0, 2.0), 22)
S["cams"]["insert:bush"] = ((O.x + 0.95, O.y + 0.25, 0.92), (BX - 0.05, BY - 0.1, 0.58), 40)
S["cams"]["insert:railkite"] = ((O.x - 0.35, O.y + 1.0, 1.35), (O.x + 0.3, O.y + 3.0, 1.45), 30)
S["cams"]["insert:kite"] = ((O.x - 0.5, O.y + 0.9, 1.2), (O.x + 2.5, O.y + 12.0, 6.0), 24)
S["cams"]["insert:kite2"] = ((O.x + 1.5, O.y + 1.2, 1.0), (O.x + 7.9, O.y + 32.0, 14.6), 30)
print("props_story1 ok; fall", f_fall0, "kite", fk0, "mum", fm0, "home", fh)
