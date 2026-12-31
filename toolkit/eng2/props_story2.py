# Story 2 (जादुई पेंसिल, Didi story, sunny garden): a glowing yellow pencil in the grass, a sheet of paper; the pencil draws a
# circle and POP a laddoo jumps out, then a pile of laddoos fills a plate; a little ant cries at the edge of a stream, the pencil
# draws a bridge (ting!) and the ant walks across to its ant hill; laddoos hop from the plate to every kid; the pencil glows "shabash".
import json
_TL2 = json.load(open("/mnt/user-data/outputs/story2/timeline.json"))
OFF2 = _TL2.get("off", 0.0)
def T(t): return F(t + OFF2)
S = SETS["garden"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def pop(obj, f, s=1.0, over=1.3):
    obj.scale = (0.01, 0.01, 0.01); obj.keyframe_insert("scale", frame=f)
    obj.scale = (s * over, s * over, s * over); obj.keyframe_insert("scale", frame=f + 6)
    obj.scale = (s, s, s); obj.keyframe_insert("scale", frame=f + 10)
END_S2 = F(_TL2["total"]) + 2
ladm = sets2.M("lad2_m", (0.98, 0.6, 0.1), 0.65, bump=0.6, bump_scale=200)
glowy = sets2.M("pen2_glow", (1.0, 0.85, 0.2), 0.4, emit=(1.0, 0.8, 0.2), emit_str=3.0)

# ---------------- paper + magic pencil ----------------
PAX, PAY = O.x + 0.4, O.y + 0.15
paper = sets2.box("paper2", (0.42, 0.3, 0.004), (PAX, PAY, 0.006), sets2.M("paper2_m", (0.98, 0.97, 0.92), 0.8), pc, 0)
PEN = bpy.data.objects.new("pen2", None); pc.objects.link(PEN)
sets2.cyl("pen2_body", 0.012, 0.2, (0, 0, 0.1), glowy, pc, 6).parent = PEN
sets2.cyl("pen2_tip", 0.012, 0.03, (0, 0, -0.012), sets2.M("pen2_wood", (0.95, 0.8, 0.6), 0.6), pc, 6).parent = PEN
sets2.cyl("pen2_lead", 0.004, 0.012, (0, 0, -0.03), sets2.M("pen2_lead", (0.1, 0.1, 0.1), 0.4), pc, 6).parent = PEN
sets2.cyl("pen2_eraser", 0.0125, 0.03, (0, 0, 0.215), sets2.M("pen2_pink", (1.0, 0.45, 0.6), 0.6), pc, 6).parent = PEN
PL = bpy.data.lights.new("pen2_L", "POINT"); PL.energy = 6; PL.color = (1, 0.85, 0.4)
plo = bpy.data.objects.new("pen2_L", PL); pc.objects.link(plo); plo.parent = PEN; plo.location = (0, 0, 0.1)
# pencil lies in the grass glowing until "mili" (9.7), then hovers over the paper and draws
GRASS = (PAX - 0.35, PAY - 0.05, 0.02)
PEN.location = GRASS; PEN.rotation_euler = (0, math.radians(88), 0.4); PEN.keyframe_insert("location", frame=1); PEN.keyframe_insert("rotation_euler", frame=1)
PEN.keyframe_insert("location", frame=T(10.6)); PEN.keyframe_insert("rotation_euler", frame=T(10.6))
vfx.emitter("pen2_found", (GRASS[0], GRASS[1], 0.06), pc, 140, T(9.6), T(11.6), 30, (1, 0.9, 0.4), size=0.012, vel_obj=(0, 0, 0.4), vel_rand=0.6, gravity=-0.05, strength=8.0, radius=0.12)
def pen_at(f, x, y, z=0.04, tilt=0.35):
    PEN.location = (x, y, z); PEN.rotation_euler = (tilt, 0, 0)
    PEN.keyframe_insert("location", frame=f); PEN.keyframe_insert("rotation_euler", frame=f)
pen_at(T(11.9), PAX, PAY, 0.16)
# draw a circle (12.0 -> 14.7): dots appear behind the pencil tip
fd0, fd1 = T(12.05), T(14.7); DOTS = []
dm = sets2.M("ink2", (0.95, 0.55, 0.1), 0.5, emit=(1.0, 0.55, 0.1), emit_str=1.5)
for k in range(24):
    a = k / 24 * 2 * math.pi; f = int(fd0 + (fd1 - fd0) * k / 24)
    x, y = PAX + 0.07 * math.cos(a), PAY + 0.07 * math.sin(a)
    pen_at(f, x, y, 0.045)
    d = sets2.cyl(f"ink2_{k}", 0.007, 0.002, (x, y, 0.009), dm, pc, 6, bevel=0); key_vis(d, 1, False); key_vis(d, f, True); DOTS.append(d)
pen_at(T(15.0), PAX + 0.14, PAY + 0.05, 0.22)
# POP (15.3): the laddoo jumps out of the paper, drawn circle vanishes
fp = T(15.4)
for d in DOTS: key_vis(d, fp, False)
L0 = sets2.sph("lad2_0", 0.06, (PAX, PAY, 0.07), ladm, pc, seg=16); key_vis(L0, 1, False); key_vis(L0, fp, True); pop(L0, fp)
L0.location = (PAX, PAY, 0.07); L0.keyframe_insert("location", frame=fp)
L0.location = (PAX, PAY, 0.32); L0.keyframe_insert("location", frame=fp + 7)
L0.location = (PAX, PAY, 0.07); L0.keyframe_insert("location", frame=fp + 14)
vfx.emitter("pop2", (PAX, PAY, 0.12), pc, 260, fp, fp + 5, 24, (1.0, 0.85, 0.35), size=0.012, vel_rand=1.6, gravity=0.2, strength=10.0, radius=0.06)
# ---------------- the laddoo pile on a plate (22 - 26): one, two, three... lots ----------------
PLX, PLY = PAX + 0.42, PAY + 0.05
plate = sets2.cyl("plate2", 0.2, 0.02, (PLX, PLY, 0.012), sets2.M("plate2_m", (0.85, 0.85, 0.9), 0.25, metal=0.8), pc, 32)
key_vis(plate, 1, False); key_vis(plate, T(21.6), True); pop(plate, T(21.6))
L0.keyframe_insert("location", frame=T(21.6))
L0.location = (PLX, PLY, 0.08); L0.keyframe_insert("location", frame=T(21.9))
PILE = [L0]
spots = [(0.0, 0.0, 0.08), (0.1, 0.0, 0.08), (-0.1, 0.0, 0.08), (0.05, 0.09, 0.08), (-0.05, 0.09, 0.08), (0.05, -0.09, 0.08), (-0.05, -0.09, 0.08),
         (0.0, 0.05, 0.18), (0.06, -0.04, 0.18), (-0.06, -0.04, 0.18), (0.0, 0.0, 0.26)]
times = [21.9, 22.7, 23.6, 24.1, 24.4, 24.7, 25.0, 25.2, 25.4, 25.6, 25.8]
for k, ((dx, dy, dz), t) in enumerate(zip(spots, times)):
    if k == 0: continue
    l_ = sets2.sph(f"lad2_{k}", 0.055, (PLX + dx, PLY + dy, dz), ladm, pc, seg=14); key_vis(l_, 1, False); key_vis(l_, T(t), True); pop(l_, T(t))
    PILE.append(l_)
    vfx.emitter(f"pile2_{k}", (PLX + dx, PLY + dy, dz + 0.04), pc, 40, T(t), T(t) + 3, 16, (1.0, 0.85, 0.35), size=0.01, vel_rand=1.2, gravity=0.2, strength=8.0, radius=0.03)
L0.location = (PLX, PLY, 0.08); L0.keyframe_insert("location", frame=T(26.0))
pen_at(T(21.0), PAX + 0.14, PAY + 0.05, 0.22)
for k, t in enumerate(times[1:]):
    pen_at(T(t) - 2, PLX + spots[k + 1][0], PLY + spots[k + 1][1] - 0.04, 0.3)

# ---------------- the stream, the crying ant, the drawn bridge ----------------
WX, WY = O.x - 2.0, O.y + 0.5
sets2.box("stream2", (0.42, 1.6, 0.02), (WX, WY, 0.012), sets2.M("stream2_m", (0.2, 0.55, 0.95), 0.05, coat=1.0, alpha=0.9), pc, 0)
for s_ in (-1, 1): sets2.box(f"bank2_{s_}", (0.06, 1.6, 0.05), (WX + s_ * 0.23, WY, 0.02), sets2.M("bank2_m", (0.45, 0.3, 0.16), 0.9, bump=0.5), pc, 0.01)
sand = sets2.M("hill2_m", (0.82, 0.66, 0.42), 0.95, bump=0.6, bump_scale=30)
AHX, AHY = WX + 0.55, WY + 0.05
sets2.sph("anthill2", 0.16, (AHX, AHY, 0.0), sand, pc, seg=20, scale=(1, 1, 0.6))
sets2.cyl("anthill2_hole", 0.03, 0.01, (AHX, AHY, 0.095), sets2.M("hole2", (0.1, 0.07, 0.04), 0.9), pc, 12, bevel=0)
blk = sets2.M("ant2_m", (0.08, 0.05, 0.04), 0.35, coat=0.6); eyew = sets2.M("ant2_eye", (1, 1, 1), 0.3)
ANT = bpy.data.objects.new("ant2", None); pc.objects.link(ANT)
for j, (x, r) in enumerate([(-0.07, 0.045), (0.0, 0.03), (0.065, 0.038)]):
    sets2.sph(f"ant2_s{j}", r, (x, 0, 0.05), blk, pc, seg=12, scale=(1.3 if j == 0 else 1, 1, 1)).parent = ANT
for s_ in (-1, 1):
    sets2.sph(f"ant2_e{s_}", 0.014, (0.095, s_ * 0.018, 0.068), eyew, pc, seg=8).parent = ANT
    sets2.sph(f"ant2_p{s_}", 0.006, (0.106, s_ * 0.018, 0.068), blk, pc, seg=6).parent = ANT
    for j in (-1, 0, 1):
        sets2.cyl(f"ant2_l{s_}{j}", 0.004, 0.08, (j * 0.025, s_ * 0.035, 0.03), blk, pc, 6, rot=(s_ * 1.0, 0, 0)).parent = ANT
    sets2.cyl(f"ant2_ant{s_}", 0.003, 0.07, (0.11, s_ * 0.015, 0.1), blk, pc, 6, rot=(s_ * 0.5, 0.6, 0)).parent = ANT
ANT.scale = (1.8, 1.8, 1.8)
A0 = (WX - 0.36, WY - 0.05, 0.0)
ANT.location = A0; ANT.rotation_euler = (0, 0, math.radians(-60)); ANT.keyframe_insert("location", frame=1); ANT.keyframe_insert("rotation_euler", frame=1)
for f in range(T(27.9), T(35.3), 3):                         # crying: little shiver
    ANT.rotation_euler = (0.06 * math.sin(f * 1.4), 0, math.radians(-60)); ANT.keyframe_insert("rotation_euler", frame=f)
for s_ in (-1, 1):
    vfx.emitter(f"anttear2_{s_}", (A0[0] + 0.08, A0[1] - 0.15 + s_ * 0.03, 0.13), pc, 24, T(28.0), T(34.5), 18, (0.45, 0.75, 1.0), size=0.01, vel_obj=(0, 0, -0.3), vel_rand=0.1, gravity=0.8, strength=3.0, radius=0.004)
# the pencil flies over and draws the bridge (35.3 - 37.4); ting! at 37.5 it turns into a wooden plank bridge
pen_at(T(34.9), PLX, PLY, 0.3)
fb0, fb1 = T(35.4), T(37.4)
BR = []
for k in range(14):
    u = k / 13; f = int(fb0 + (fb1 - fb0) * u); x = WX - 0.32 + 0.64 * u
    pen_at(f, x, WY - 0.06 + (0.12 if k % 2 else 0.0), 0.09)
    for yy in (-0.06, 0.06):
        d = sets2.cyl(f"bink2_{k}_{yy}", 0.008, 0.003, (x, WY + yy, 0.06), dm, pc, 6, bevel=0); key_vis(d, 1, False); key_vis(d, f, True); BR.append(d)
pen_at(T(37.6), WX, WY + 0.25, 0.35)
fting = T(37.5)
for d in BR: key_vis(d, fting + 2, False)
BRIDGE = bpy.data.objects.new("bridge2", None); pc.objects.link(BRIDGE); BRIDGE.location = (WX, WY, 0.05)
wd = sets2.M("bridge2_m", (0.85, 0.6, 0.3), 0.6, emit=(0.4, 0.25, 0.1), emit_str=0.3)
for k in range(7):
    sets2.box(f"bridge2_p{k}", (0.085, 0.16, 0.012), (-0.27 + k * 0.09, 0, 0.0), wd, pc, 0.003).parent = BRIDGE
for s_ in (-1, 1): sets2.box(f"bridge2_r{s_}", (0.66, 0.012, 0.012), (0, s_ * 0.075, 0.05), wd, pc, 0.003).parent = BRIDGE
key_vis(BRIDGE, 1, False); key_vis(BRIDGE, fting, True); pop(BRIDGE, fting, 1.0, 1.15)
vfx.emitter("ting2", (WX, WY, 0.12), pc, 320, fting, fting + 6, 26, (1.0, 0.95, 0.6), size=0.012, vel_rand=1.8, gravity=0.0, strength=12.0, radius=0.2)
# ant walks over the bridge to the ant hill (38.0 - 41.0), happy hop at the end
fa0, fa1 = T(38.0), T(41.0)
path = [A0, (WX - 0.3, WY, 0.06), (WX + 0.3, WY, 0.06), (AHX - 0.15, AHY - 0.02, 0.02)]
segs = [math.dist(path[i], path[i + 1]) for i in range(3)]; tot = sum(segs)
for f in range(fa0, fa1 + 1, 2):
    dd = tot * ease((f - fa0) / (fa1 - fa0))
    for i, Ls in enumerate(segs):
        if dd <= Ls or i == 2:
            u = min(1.0, dd / Ls); p = tuple(path[i][j] + (path[i + 1][j] - path[i][j]) * u for j in range(3))
            h = math.atan2(path[i + 1][1] - path[i][1], path[i + 1][0] - path[i][0]); break
        dd -= Ls
    ANT.location = (p[0], p[1], p[2] + 0.012 * abs(math.sin(f * 0.9))); ANT.rotation_euler = (0, 0, h)
    ANT.keyframe_insert("location", frame=f); ANT.keyframe_insert("rotation_euler", frame=f)
for k, dz in enumerate((0.08, 0.0, 0.06, 0.0)):
    ANT.location = (AHX - 0.15, AHY - 0.02, 0.02 + dz); ANT.keyframe_insert("location", frame=fa1 + 4 + k * 4)
ANT.rotation_euler = (0, 0, math.radians(-100)); ANT.keyframe_insert("rotation_euler", frame=fa1 + 6)

# ---------------- sharing (49.4 - 52.3): laddoos hop from the plate to every kid ----------------
pen_at(T(42.0), PLX + 0.2, PLY + 0.1, 0.35)
CAST2 = _TL2["scenes"][0]["cast"]
fs0 = T(49.6)
kids_order = ["vanu", "aarav", "himank", "buddy", "vihaan"]
for k, kid in enumerate(kids_order):
    cx, cy = O.x + CAST2[kid][0], O.y + CAST2[kid][1]
    l_ = PILE[(k * 2 + 1) % len(PILE)]; f0 = fs0 + k * 9; start = l_.location.copy()
    tgt = (cx + 0.05, cy - 0.2, 0.78)
    l_.keyframe_insert("location", frame=f0)
    for j in range(1, 9):
        u = j / 8; x = start[0] + (tgt[0] - start[0]) * u; y = start[1] + (tgt[1] - start[1]) * u
        z = start[2] + (tgt[2] - start[2]) * u + 0.6 * math.sin(math.pi * u)
        l_.location = (x, y, z); l_.keyframe_insert("location", frame=f0 + j * 2)
    key_vis(l_, f0 + 40, False)
    vfx.emitter(f"share2_{k}", tgt, pc, 50, f0 + 16, f0 + 20, 18, (1.0, 0.85, 0.35), size=0.012, vel_rand=1.2, gravity=0.0, strength=8.0, radius=0.05)
# ---------------- the pencil glows bright: "shabash!" (55.4 - 60.2) ----------------
fg0 = T(55.4)
pen_at(fg0 - 6, PAX, PAY, 0.35); pen_at(fg0 + 30, PAX, PAY, 0.55, 0.0)
for f in range(fg0, T(60.4), 4):
    PEN.rotation_euler = (0, 0, (f - fg0) * 0.15); PEN.keyframe_insert("rotation_euler", frame=f)
glowy.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=fg0)
glowy.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 14.0
glowy.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=fg0 + 12)
glowy.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0
glowy.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=T(61.0))
PL.keyframe_insert("energy", frame=fg0); PL.energy = 60; PL.keyframe_insert("energy", frame=fg0 + 12); PL.energy = 6; PL.keyframe_insert("energy", frame=T(61.0))
vfx.emitter("shabash2", (PAX, PAY, 0.6), pc, 400, T(57.4), T(58.4), 30, (1.0, 0.9, 0.4), size=0.015, vel_rand=2.0, gravity=0.0, strength=10.0, radius=0.15)

# ---------------- cameras (behind the kids' line, y > O.y-0.8) ----------------
S["cams"]["insert:pencil"] = ((GRASS[0] - 0.45, GRASS[1] - 0.55, 0.45), (GRASS[0] + 0.1, GRASS[1] + 0.05, 0.05), 40)
S["cams"]["insert:paper"] = ((PAX + 0.2, PAY - 0.65, 0.62), (PAX + 0.2, PAY + 0.05, 0.08), 36)
S["cams"]["insert:ant"] = ((WX + 0.15, WY - 0.75, 0.45), (WX + 0.05, WY + 0.05, 0.05), 36)
S["cams"]["insert:glow"] = ((PAX - 0.1, PAY - 0.7, 0.55), (PAX, PAY, 0.42), 34)
print("props_story2 ok; pop", fp, "bridge", fting, "share", fs0, "glow", fg0)
