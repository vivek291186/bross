# Song 30 (My Bedtime Monster, lullaby, bedroom): two big glowing eyes blink inside the pillow fort ("something by the closet"),
# on the chorus a shy fluffy blue monster with a tiny horn shuffles out and waves; on "Himank switched on the starry night light"
# the night-light glows and stars spin across the ceiling; on "Monster yawned" his mouth opens wide; on the final chorus his
# eyes close and little Zzz bubbles float up while he sways asleep.
import json
_LN = json.load(open("/mnt/user-data/outputs/song30/lines.json"))["lines"]
S = SETS["bedroom"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def sect(n): return [l for l in _LN if l["sect"] == n]
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
v1_30 = sect("Verse"); pre30 = sect("Pre-Chorus"); ch30 = sect("Chorus"); v2_30 = sect("Verse2"); br30 = sect("Bridge"); out30 = sect("Outro")
END30 = F(_LN[-1]["t1"]) + 200
FX, FY = S["fort"]
# ---------------- the monster ----------------
MON = bpy.data.objects.new("mon30", None); pc.objects.link(MON)
fur = sets2.M("mon30_fur", (0.25, 0.5, 0.95), 0.9, bump=0.9, bump_scale=300)
belly = sets2.M("mon30_belly", (0.55, 0.78, 1.0), 0.9, bump=0.6, bump_scale=300)
sets2.sph("mon30_body", 0.3, (0, 0, 0.36), fur, pc, seg=28, scale=(1.0, 0.9, 1.1)).parent = MON
sets2.sph("mon30_belly", 0.2, (0, -0.16, 0.3), belly, pc, seg=20, scale=(1.0, 0.45, 1.1)).parent = MON
for s_ in (-1, 1):
    sets2.sph(f"mon30_foot{s_}", 0.09, (s_ * 0.14, -0.05, 0.05), fur, pc, seg=14, scale=(1.0, 1.3, 0.6)).parent = MON
    sets2.sph(f"mon30_ear{s_}", 0.07, (s_ * 0.2, 0.0, 0.66), fur, pc, seg=12, scale=(0.8, 0.5, 1.2)).parent = MON
ARMS = []
for s_ in (-1, 1):
    ap = bpy.data.objects.new(f"mon30_armp{s_}", None); pc.objects.link(ap); ap.parent = MON; ap.location = (s_ * 0.27, -0.02, 0.42)
    sets2.sph(f"mon30_arm{s_}", 0.07, (s_ * 0.06, 0, -0.08), fur, pc, seg=12, scale=(0.8, 0.8, 1.5)).parent = ap
    ARMS.append((ap, s_))
sets2.cyl("mon30_horn", 0.035, 0.12, (0, 0.0, 0.72), sets2.M("mon30_horn", (1.0, 0.85, 0.3), 0.4), pc, 10).parent = MON
eyew = sets2.M("mon30_eye", (1, 1, 1), 0.3, emit=(0.9, 1.0, 0.8), emit_str=3.0)
ink = sets2.M("mon30_ink", (0.04, 0.03, 0.08), 0.3)
LIDS = []
for s_ in (-1, 1):
    e = sets2.sph(f"mon30_eye{s_}", 0.085, (s_ * 0.1, -0.22, 0.5), eyew, pc, seg=16, scale=(1, 0.5, 1.1)); e.parent = MON
    sets2.sph(f"mon30_pup{s_}", 0.04, (s_ * 0.1, -0.265, 0.49), ink, pc, seg=12, scale=(1, 0.5, 1.1)).parent = MON
    lid = bpy.data.objects.new(f"mon30_lidp{s_}", None); pc.objects.link(lid); lid.parent = MON; lid.location = (s_ * 0.1, -0.23, 0.5)
    sets2.sph(f"mon30_lid{s_}", 0.09, (0, 0, 0), fur, pc, seg=16, scale=(1.05, 0.55, 1.15)).parent = lid
    LIDS.append(lid)
MOUTH = sets2.sph("mon30_mouth", 0.07, (0, -0.255, 0.36), ink, pc, seg=14, scale=(1.0, 0.4, 0.45)); MOUTH.parent = MON
for s_ in (-1, 1): sets2.sph(f"mon30_cheek{s_}", 0.04, (s_ * 0.18, -0.22, 0.38), sets2.M("mon30_ck", (1, 0.55, 0.7), 0.6), pc, seg=10, scale=(1, 0.4, 0.7)).parent = MON
# lids: open (scale z 0.05 = hidden up) / closed (1.0)
def lids(f, closed):
    for l in LIDS:
        l.scale = (1, 1, 1.0 if closed else 0.05); l.location.z = 0.5 + (0.0 if closed else 0.08); l.keyframe_insert("scale", frame=f); l.keyframe_insert("location", frame=f)
lids(1, False)
HIDE = (FX, FY + 0.15, 0.0); PEEK = (FX - 0.05, FY - 0.15, 0.0); OUTP = (FX - 0.7, FY - 0.95, 0.0)
MON.location = HIDE; MON.rotation_euler = (0, 0, math.radians(15)); MON.keyframe_insert("location", frame=1); MON.keyframe_insert("rotation_euler", frame=1)
# body is in darkness until the chorus: only the glowing eyes show first (verse 1 line 4 + pre-chorus)
BODY_PARTS = [o for o in MON.children_recursive if not o.name.startswith(("mon30_eye", "mon30_pup"))]
fpk = F(v1_30[3]["t0"]) if len(v1_30) > 3 else F(_LN[4]["t0"])
fch = F(ch30[0]["t0"]) if ch30 else fpk + 300
for o in [MON] + list(MON.children_recursive): key_vis(o, 1, False)
for o in MON.children_recursive:
    if o.name.startswith(("mon30_eye", "mon30_pup")): key_vis(o, fpk, True)
for o in BODY_PARTS: key_vis(o, fch, True)
key_vis(MON, fpk, True)
for o in MON.children_recursive:
    if o.name.startswith(("mon30_eye", "mon30_pup")): continue
    if o in BODY_PARTS: pass
# blinks in the dark
for k, f in enumerate(range(fpk + 30, fch, 60)):
    lids(f - 2, False); lids(f, True); lids(f + 4, False)
# chorus: shuffles out shyly, waves (chorus line 4 "not scary at all")
MON.keyframe_insert("location", frame=fch)
MON.location = PEEK; MON.keyframe_insert("location", frame=fch + 30)
for f in range(fch + 30, fch + 130, 6):
    u = (f - fch - 30) / 100; MON.location = (PEEK[0] + (OUTP[0] - PEEK[0]) * u, PEEK[1] + (OUTP[1] - PEEK[1]) * u, 0.04 * abs(math.sin(f * 0.25)))
    MON.keyframe_insert("location", frame=f)
MON.location = OUTP; MON.keyframe_insert("location", frame=fch + 132)
MON.rotation_euler = (0, 0, math.radians(-10)); MON.keyframe_insert("rotation_euler", frame=fch + 132)
vfx.emitter("mon30_reveal", (FX - 0.2, FY - 0.4, 0.5), pc, 160, fch, fch + 8, 30, (0.6, 0.8, 1.0), size=0.012, vel_rand=1.2, gravity=0.0, strength=8.0, radius=0.3)
def arm(f, s_, ang):
    for ap, ss_ in ARMS:
        if ss_ == s_: ap.rotation_euler = (0, s_ * ang, 0); ap.keyframe_insert("rotation_euler", frame=f)
arm(1, -1, 0.0); arm(1, 1, 0.0)
if len(ch30) > 3:
    fw = F(ch30[3]["t0"])
    arm(fw, -1, 0.0)
    for k in range(6): arm(fw + 6 + k * 8, -1, 2.4 if k % 2 == 0 else 1.8)
    arm(fw + 60, -1, 0.0)
# gentle idle sway from the chorus on
for f in range(fch + 140, END30, 12):
    MON.rotation_euler = (0, 0.05 * math.sin(f * 0.05), math.radians(-10)); MON.keyframe_insert("rotation_euler", frame=f)
# ---------------- starry night light (verse 2 line 3) ----------------
fnl = F(v2_30[2]["t0"]) + 20 if len(v2_30) > 2 else fch + 400
NL = bpy.data.objects.get("bedroom_nightlight")
nlL = bpy.data.lights.new("nl30_L", "POINT"); nlL.color = (1.0, 0.85, 0.55); nlL.energy = 0
nlo = bpy.data.objects.new("nl30_L", nlL); pc.objects.link(nlo); nlo.location = (O.x - 1.0, O.y + 2.3, 0.9)
nlL.keyframe_insert("energy", frame=fnl); nlL.energy = 120; nlL.keyframe_insert("energy", frame=fnl + 12)
STARS = bpy.data.objects.new("stars30", None); pc.objects.link(STARS); STARS.location = (O.x - 0.2, O.y + 0.3, 2.84)
stm = sets2.M("stars30_m", (1, 0.95, 0.6), 0.3, emit=(1.0, 0.92, 0.55), emit_str=6.0)
rs = random.Random(30)
for k in range(46):
    r = rs.uniform(0.3, 3.2); a = rs.uniform(0, 2 * math.pi)
    sets2.sph(f"stars30_{k}", rs.uniform(0.025, 0.05), (r * math.cos(a), r * math.sin(a) * 0.8, 0), stm, pc, seg=8, scale=(1, 1, 0.3)).parent = STARS
key_vis(STARS, 1, False); key_vis(STARS, fnl, True)
STARS.scale = (0.05, 0.05, 1); STARS.keyframe_insert("scale", frame=fnl); STARS.scale = (1, 1, 1); STARS.keyframe_insert("scale", frame=fnl + 20)
for f in range(fnl, END30, 10):
    STARS.rotation_euler = (0, 0, (f - fnl) * 0.004); STARS.keyframe_insert("rotation_euler", frame=f)
vfx.emitter("nl30_spark", (O.x - 1.0, O.y + 2.5, 0.75), pc, 200, fnl, fnl + 10, 30, (1.0, 0.9, 0.6), size=0.015, vel_obj=(0, 0, 1.5), vel_rand=1.0, gravity=0.0, strength=8.0, radius=0.1)
# ---------------- the big yawn (bridge line 3) ----------------
fy = F(br30[2]["t0"]) if len(br30) > 2 else fnl + 300
MOUTH.keyframe_insert("scale", frame=fy)
MOUTH.scale = (1.4, 0.4, 2.4); MOUTH.keyframe_insert("scale", frame=fy + 12); MOUTH.keyframe_insert("scale", frame=fy + 50)
MOUTH.scale = (1.0, 0.4, 0.45); MOUTH.keyframe_insert("scale", frame=fy + 66)
arm(fy, -1, 0.0); arm(fy, 1, 0.0); arm(fy + 14, -1, 2.6); arm(fy + 14, 1, 2.6); arm(fy + 50, -1, 2.6); arm(fy + 50, 1, 2.6); arm(fy + 66, -1, 0.0); arm(fy + 66, 1, 0.0)
lids(fy, False); lids(fy + 10, True); lids(fy + 56, True); lids(fy + 66, False)
# ---------------- falls asleep on the final chorus: eyes close, Zzz bubbles ----------------
fc30 = ch30[4:] if len(ch30) > 4 else ch30[-2:]
fsl = F(fc30[0]["t0"]) if fc30 else fy + 200
lids(fsl, False); lids(fsl + 24, True)
zm = sets2.M("zzz30_m", (0.8, 0.9, 1.0), 0.3, emit=(0.8, 0.9, 1.0), emit_str=1.5, alpha=0.8)
for k in range(10):
    fz = fsl + 40 + k * 60
    if fz > END30 - 20: break
    z_ = sets2.sph(f"zzz30_{k}", 0.05 + 0.01 * (k % 3), (OUTP[0] + 0.15, OUTP[1] - 0.1, 0.75), zm, pc, seg=10)
    key_vis(z_, 1, False); key_vis(z_, fz, True); key_vis(z_, fz + 70, False)
    z_.keyframe_insert("location", frame=fz)
    z_.location = (OUTP[0] + 0.35 + 0.1 * math.sin(k), OUTP[1] - 0.1, 1.35); z_.keyframe_insert("location", frame=fz + 70)
    z_.scale = (0.3, 0.3, 0.3); z_.keyframe_insert("scale", frame=fz); z_.scale = (1.4, 1.4, 1.4); z_.keyframe_insert("scale", frame=fz + 70)
# cameras (behind the kids' line, y > O.y-0.8)
S["cams"]["insert:monster"] = ((FX - 1.25, O.y - 0.5, 0.8), (FX - 0.45, FY - 0.55, 0.42), 32)
S["cams"]["insert:ceiling"] = ((O.x + 0.2, O.y - 0.6, 1.1), (O.x - 0.1, O.y + 1.2, 2.85), 20)
print("props_song30 ok; peek", fpk, "reveal", fch, "nightlight", fnl, "yawn", fy, "sleep", fsl)
