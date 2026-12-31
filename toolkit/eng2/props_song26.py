# Song 26 (Sandcastle vs The Wave, story song, beach set): the sandcastle grows pat by pat through verse 1, shells pop on top
# in the pre-chorus, a GIANT WAVE rolls in from the sea at the end of the chorus and in verse 2 it crashes over the castle,
# which slumps into a flat sand heap (sand spray). On the bridge "Hands together, one, two, three!" the castle rises again,
# even bigger, with three colourful flags; confetti on the final chorus and the outro hooray.
import json
_LN = json.load(open("/mnt/user-data/outputs/song26/lines.json"))["lines"]
S = SETS["beach"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def sect(n): return [l for l in _LN if l["sect"] == n]
CX26, CY26 = S["castle"]
intro26 = sect("Intro"); v1_26 = sect("Verse"); pre26 = sect("Pre-Chorus"); ch26 = sect("Chorus"); v2_26 = sect("Verse2"); br26 = sect("Bridge"); out26 = sect("Outro")
# castle pivot: parent every castle piece to one empty at the castle foot so it can grow / slump / rebuild
CAS = bpy.data.objects.new("castle26", None); pc.objects.link(CAS); CAS.location = (CX26, CY26, 0.0)
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.name.startswith("beach_castle") or o.name in ("beach_flagpole", "beach_flag"):
        mw = o.matrix_world.copy(); o.parent = CAS; o.matrix_parent_inverse = CAS.matrix_world.inverted(); o.matrix_world = mw
def ckey(f, sx, sz):
    CAS.scale = (sx, sx, sz); CAS.keyframe_insert("scale", frame=max(1, int(f)))
# verse 1 + pre-chorus: grows in steps (one step per line, a little "pat" squash each time)
grow = v1_26 + pre26
ckey(1, 0.35, 0.25)
for i, l in enumerate(grow):
    f = F(l["t0"]); s_ = 0.35 + 0.65 * (i + 1) / len(grow)
    ckey(f, 0.35 + 0.65 * i / len(grow), 0.25 + 0.75 * i / len(grow))
    ckey(f + 10, s_ * 1.04, s_ * 0.92); ckey(f + 18, s_, s_)
    vfx.emitter(f"pat26_{i}", (CX26, CY26 - 0.3, 0.2), pc, 60, f + 8, f + 12, 20, (0.95, 0.82, 0.58), size=0.015, vel_rand=0.8, gravity=1.0, strength=1.0, radius=0.3)
# shells on top (pre-chorus line 2)
shm = [sets2.M("shell26_%d" % k, c_, 0.4, coat=0.8) for k, c_ in enumerate([(1, 0.7, 0.75), (1, 0.95, 0.8), (0.75, 0.85, 1)])]
SH = []
for k in range(6):
    a = k / 6 * 2 * math.pi
    sh = sets2.sph(f"shell26_{k}", 0.05, (CX26 + 0.62 * math.cos(a), CY26 + 0.62 * math.sin(a), 0.37), shm[k % 3], pc, seg=10, scale=(1, 1, 0.5))
    SH.append(sh); key_vis(sh, 1, False)
fsh = F(pre26[1]["t0"]) if len(pre26) > 1 else F(ch26[0]["t0"]) - 48
for k, sh in enumerate(SH): key_vis(sh, fsh + k * 4, True)
# ---------------- the giant wave ----------------
wm = sets2.M("wave26", (0.1, 0.55, 0.85), 0.05, coat=1.0, alpha=0.85)
fm = sets2.M("foam26", (1, 1, 1), 0.6, emit=(1, 1, 1), emit_str=0.4)
WAVE = bpy.data.objects.new("wave26", None); pc.objects.link(WAVE)
body = sets2.cyl("wave26_body", 0.9, 4.2, (0, 0, 0), wm, pc, 40, rot=(0, math.radians(90), 0)); body.scale = (1, 1, 1); body.parent = WAVE
body.location = (0, 0.3, 0.0); body.scale = (1.0, 0.7, 1.0)
lip = sets2.cyl("wave26_lip", 0.32, 4.2, (0, -0.45, 0.72), fm, pc, 24, rot=(0, math.radians(90), 0)); lip.parent = WAVE
for k in range(10):
    sets2.sph(f"wave26_fm{k}", 0.18, (-2.0 + k * 0.45, -0.55, 0.82 + 0.06 * math.sin(k)), fm, pc, seg=10).parent = WAVE
far = (CX26 + 0.6, CY26 + 16, -1.2)
WAVE.location = far; WAVE.keyframe_insert("location", frame=1)
key_vis(WAVE, 1, False)
fw0 = F(ch26[3]["t0"]) if len(ch26) >= 4 else F(v2_26[0]["t0"]) - 96
fhit = F(v2_26[0]["t0"]) + 30 if v2_26 else fw0 + 120
key_vis(WAVE, fw0, True)
WAVE.keyframe_insert("location", frame=fw0)
WAVE.location = (CX26 + 0.6, CY26 + 7, -0.2); WAVE.keyframe_insert("location", frame=fhit - 40)
WAVE.location = (CX26 + 0.4, CY26 + 0.2, 0.0); WAVE.keyframe_insert("location", frame=fhit)
WAVE.scale = (1, 1, 1); WAVE.keyframe_insert("scale", frame=fhit)
WAVE.location = (CX26 + 0.4, CY26 - 0.6, -0.5); WAVE.scale = (1, 1.4, 0.3); WAVE.keyframe_insert("location", frame=fhit + 16); WAVE.keyframe_insert("scale", frame=fhit + 16)
WAVE.location = (CX26 + 0.4, CY26 + 3.0, -1.3); WAVE.keyframe_insert("location", frame=fhit + 60); WAVE.keyframe_insert("scale", frame=fhit + 60)
key_vis(WAVE, fhit + 60, False)
vfx.emitter("splash26", (CX26 + 0.3, CY26 - 0.1, 0.6), pc, 600, fhit - 2, fhit + 10, 34, (0.8, 0.92, 1.0), size=0.03, vel_obj=(0, -1.0, 2.4), vel_rand=1.6, gravity=1.0, strength=1.5, radius=1.2)
# castle slumps (swoosh) and stays a flat heap through verse 2
ckey(fhit, 1.0, 1.0); ckey(fhit + 10, 1.35, 0.22)
for o in [bpy.data.objects.get("beach_flagpole"), bpy.data.objects.get("beach_flag")] + SH:
    if o: key_vis(o, fhit + 6, False)
vfx.emitter("sandspray26", (CX26, CY26, 0.35), pc, 300, fhit + 2, fhit + 12, 30, (0.9, 0.78, 0.55), size=0.02, vel_rand=1.8, gravity=1.0, strength=1.0, radius=0.5)
# bridge: rebuild together, even bigger
fr0 = F(br26[2]["t0"]) if len(br26) >= 3 else F(br26[0]["t0"])
ckey(fr0, 1.35, 0.22)
for k, tt in enumerate((0, 20, 40)):
    s_ = 1.35 if k < 2 else 1.4
    ckey(fr0 + tt + 14, 1.0 + 0.2 * (k + 1), 0.22 + 0.42 * (k + 1))
ckey(fr0 + 90, 1.55, 1.55)
vfx.emitter("rebuild26", (CX26, CY26, 0.9), pc, 260, fr0 + 50, fr0 + 100, 30, (1, 0.95, 0.6), size=0.02, vel_rand=1.5, gravity=0.0, strength=6.0, radius=1.0)
# three new colourful flags on the bigger castle
FL = []
for k, (dx, cl) in enumerate([(-0.5, (1, 0.2, 0.3)), (0.0, (1, 0.8, 0.1)), (0.5, (0.2, 0.6, 1))]):
    g = bpy.data.objects.new(f"flag26_{k}", None); pc.objects.link(g); g.location = (CX26 + dx * 1.2, CY26 + (0.0 if k == 1 else -0.2), 0)
    sets2.cyl(f"flag26_{k}_pole", 0.015, 0.6, (0, 0, (2.0 if k == 1 else 1.55) - 0.3), sets2.M("flag26_pole", (1, 1, 1), 0.3), pc, 8).parent = g
    sets2.box(f"flag26_{k}_cloth", (0.01, 0.28, 0.17), (0, 0.14, (2.0 if k == 1 else 1.55) - 0.08), sets2.M(f"flag26_c{k}", cl, 0.5, emit=cl, emit_str=0.3), pc, 0).parent = g
    key_vis(g, 1, False); key_vis(g, fr0 + 92 + k * 6, True); FL.append(g)
# confetti on the final chorus + outro
fc26 = ch26[4:] if len(ch26) > 4 else ch26[-1:]
for j, l in enumerate(fc26[:1] + out26[:1]):
    f0 = F(l["t0"])
    vfx.emitter(f"conf26_{j}", (O.x, O.y + 0.3, 3.6), pc, 700, f0, f0 + 80, 70, (1.0, 0.5, 0.8), size=0.03, vel_rand=1.5, gravity=0.4, strength=4.0, radius=3.0)
S["cams"]["insert:castle"] = ((CX26 - 0.9, CY26 - 3.0, 1.0), (CX26, CY26, 0.6), 30)
S["cams"]["insert:wave"] = ((CX26 - 2.6, CY26 - 3.6, 1.4), (CX26 + 0.3, CY26 + 4.0, 0.4), 24)
S["cams"]["high_wide"] = ((O.x + 0.3, O.y - 6.0, 3.2), (O.x + 0.6, O.y + 0.8, 0.5), 24)
print("props_song26 ok; wave", fw0, "hit", fhit, "rebuild", fr0)
