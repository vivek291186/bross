# Song 27 (Grandma's Magic Garden, story song, grandma set): a little seed bag by the mud patch, three soil mounds on
# "dig a little hole", a magic shimmer on "something is starting to grow", watering rain drops in verse 2 and three green
# sprouts that pop up, the sprouts grow leaf by leaf on the bridge, then a GIANT PUMPKIN pops out of the patch. Confetti.
import json
_LN = json.load(open("/mnt/user-data/outputs/song27/lines.json"))["lines"]
S = SETS["grandma"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def sect(n): return [l for l in _LN if l["sect"] == n]
v1_27 = sect("Verse"); pre27 = sect("Pre-Chorus"); ch27 = sect("Chorus"); v2_27 = sect("Verse2"); br27 = sect("Bridge"); out27 = sect("Outro")
PX, PY = S["mud"]
soil = sets2.M("soil27", (0.36, 0.22, 0.12), 0.95, bump=0.6, bump_scale=30)
leaf = sets2.M("leaf27", (0.25, 0.75, 0.2), 0.6)
# seed bag (verse 1 line 1)
BAG = bpy.data.objects.new("bag27", None); pc.objects.link(BAG); BAG.location = (PX - 0.95, PY - 0.3, 0)
sets2.sph("bag27_b", 0.12, (0, 0, 0.12), sets2.M("bag27m", (0.6, 0.42, 0.22), 0.9), pc, seg=14, scale=(1, 1, 1.25)).parent = BAG
sets2.cyl("bag27_tie", 0.05, 0.05, (0, 0, 0.27), sets2.M("bag27t", (0.9, 0.2, 0.2), 0.5), pc, 12).parent = BAG
key_vis(BAG, 1, False); key_vis(BAG, F(v1_27[0]["t0"]), True)
# three planting mounds (dig a little hole)
SP = [(-0.45, 0.0), (0.0, 0.15), (0.45, 0.0)]
fd = F(v1_27[2]["t0"]) if len(v1_27) > 2 else F(_LN[3]["t0"])
for k, (dx, dy) in enumerate(SP):
    m = sets2.sph(f"mound27_{k}", 0.16, (PX + dx, PY + dy, 0.0), soil, pc, seg=14, scale=(1, 1, 0.45))
    key_vis(m, 1, False); key_vis(m, fd + k * 12, True)
    vfx.emitter(f"dig27_{k}", (PX + dx, PY + dy, 0.05), pc, 50, fd + k * 12, fd + k * 12 + 4, 18, (0.4, 0.26, 0.14), size=0.02, vel_obj=(0, 0, 1.6), vel_rand=1.0, gravity=1.0, strength=0.5, radius=0.1)
# magic shimmer (pre-chorus 2)
fm = F(pre27[1]["t0"]) if len(pre27) > 1 else fd + 200
vfx.emitter("shimmer27", (PX, PY + 0.05, 0.15), pc, 220, fm, fm + 70, 40, (0.6, 1.0, 0.5), size=0.018, vel_obj=(0, 0, 0.6), vel_rand=0.5, gravity=-0.05, strength=6.0, radius=0.5)
# watering drops (verse 2 line 1)
fw = F(v2_27[0]["t0"]) if v2_27 else fm + 400
vfx.emitter("water27", (PX, PY, 1.6), pc, 500, fw, fw + 80, 16, (0.55, 0.8, 1.0), size=0.014, vel_obj=(0, 0, -3.5), vel_rand=0.2, gravity=1.0, strength=1.2, radius=0.6)
# sprouts pop up on verse 2 line 4, then grow through the bridge
fs = F(v2_27[3]["t0"]) + 10 if len(v2_27) > 3 else fw + 300
SPR = []
for k, (dx, dy) in enumerate(SP):
    g = bpy.data.objects.new(f"sprout27_{k}", None); pc.objects.link(g); g.location = (PX + dx, PY + dy, 0.05)
    sets2.cyl(f"sprout27_{k}_stem", 0.02, 0.3, (0, 0, 0.15), leaf, pc, 8).parent = g
    for s_ in (-1, 1):
        lf = sets2.sph(f"sprout27_{k}_lf{s_}", 0.07, (s_ * 0.07, 0, 0.3), leaf, pc, seg=10, scale=(1.4, 0.6, 0.25)); lf.parent = g; lf.rotation_euler = (0, s_ * 0.4, 0)
    key_vis(g, 1, False); key_vis(g, fs + k * 6, True)
    g.scale = (0.01, 0.01, 0.01); g.keyframe_insert("scale", frame=fs + k * 6)
    g.scale = (1, 1, 1.2); g.keyframe_insert("scale", frame=fs + k * 6 + 8)
    g.scale = (1, 1, 1); g.keyframe_insert("scale", frame=fs + k * 6 + 12)
    SPR.append(g)
for j, l in enumerate(br27[:2]):
    f0 = F(l["t0"])
    for g in SPR:
        g.keyframe_insert("scale", frame=f0)
        s_ = 1.6 + j * 0.8; g.scale = (s_, s_, s_ * 1.2); g.keyframe_insert("scale", frame=f0 + 14)
# GIANT pumpkin pops out (bridge line 4)
fp = F(br27[3]["t0"]) if len(br27) > 3 else F(_LN[-6]["t0"])
for g in SPR: key_vis(g, fp + 4, False)
PUM = bpy.data.objects.new("pumpkin27", None); pc.objects.link(PUM); PUM.location = (PX, PY + 0.2, 0)
pm = sets2.M("pumpkin27m", (1.0, 0.5, 0.05), 0.45, coat=0.4)
for k in range(8):
    a_ = k / 8 * 2 * math.pi
    sets2.sph(f"pumpkin27_l{k}", 0.42, (0.28 * math.cos(a_), 0.28 * math.sin(a_), 0.5), pm, pc, seg=20, scale=(1, 1, 1.15)).parent = PUM
sets2.sph("pumpkin27_core", 0.55, (0, 0, 0.5), pm, pc, seg=24, scale=(1, 1, 0.95)).parent = PUM
sets2.cyl("pumpkin27_stem", 0.07, 0.3, (0, 0, 1.08), sets2.M("pumpkin27s", (0.35, 0.55, 0.15), 0.7), pc, 10, rot=(0.25, 0, 0)).parent = PUM
lf_ = sets2.sph("pumpkin27_leaf", 0.22, (0.25, 0.1, 1.02), leaf, pc, seg=12, scale=(1.4, 0.9, 0.15)); lf_.parent = PUM
key_vis(PUM, 1, False); key_vis(PUM, fp, True)
PUM.scale = (0.01, 0.01, 0.01); PUM.keyframe_insert("scale", frame=fp)
PUM.scale = (1.25, 1.25, 1.1); PUM.keyframe_insert("scale", frame=fp + 12)
PUM.scale = (1.1, 1.1, 1.0); PUM.keyframe_insert("scale", frame=fp + 18)
vfx.emitter("pumpop27", (PX, PY + 0.2, 0.7), pc, 400, fp, fp + 8, 34, (1, 0.9, 0.5), size=0.025, vel_rand=2.0, gravity=0.0, strength=6.0, radius=0.6)
# confetti on the final chorus + outro
fc27 = ch27[4:5] + out27[:1]
for j, l in enumerate(fc27):
    f0 = F(l["t0"])
    vfx.emitter(f"conf27_{j}", (O.x, O.y + 0.3, 3.6), pc, 700, f0, f0 + 80, 70, (1.0, 0.6, 0.2), size=0.03, vel_rand=1.5, gravity=0.4, strength=4.0, radius=3.0)
S["cams"]["insert:patch"] = ((PX - 1.0, O.y - 0.6, 1.1), (PX, PY + 0.05, 0.15), 30)
S["cams"]["insert:pumpkin"] = ((PX - 1.6, O.y - 0.7, 1.4), (PX, PY + 0.2, 0.6), 26)
print("props_song27 ok; dig", fd, "sprouts", fs, "pumpkin", fp)
