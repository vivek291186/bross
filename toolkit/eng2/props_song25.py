# Song 25 (Space Bus to the Stars, story song, planet set): a yellow SPACE BUS with rocket boosters lands in the intro,
# lifts off and hovers with flames + star streaks on "up we go" and the chorus, planets pop into the sky one by one in verse 2
# (Mars, Saturn with a ring, Jupiter) while three little green aliens pop up by the dome house and wave, the bus flies off
# home on the bridge and lands again (dust puff) on "Landing!" in the outro. Confetti + sparkles on the final chorus.
import json
_LN = json.load(open("/mnt/user-data/outputs/song25/lines.json"))["lines"]
S = SETS["planet"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def sect(n): return [l for l in _LN if l["sect"] == n]
END = F(_LN[-1]["t1"]) + 120
# ---------------- the space bus ----------------
yel = sets2.M("bus25_yel", (1.0, 0.78, 0.08), 0.35, coat=0.6)
blk = sets2.M("bus25_blk", (0.06, 0.06, 0.07), 0.5)
win = sets2.M("bus25_win", (0.55, 0.85, 1.0), 0.1, emit=(0.4, 0.75, 1.0), emit_str=0.6)
wht = sets2.M("bus25_wht", (0.95, 0.95, 0.97), 0.3, coat=0.5)
red = sets2.M("bus25_red", (0.9, 0.15, 0.15), 0.35, coat=0.5)
flm = sets2.M("bus25_flame", (1.0, 0.6, 0.1), 0.5, emit=(1.0, 0.55, 0.1), emit_str=14.0)
lite = sets2.M("bus25_lite", (1, 1, 0.8), 0.2, emit=(1, 0.95, 0.6), emit_str=6.0)
BUS = bpy.data.objects.new("bus25", None); pc.objects.link(BUS)
def P(o): o.parent = BUS; return o
P(sets2.box("bus25_body", (2.4, 1.0, 0.95), (0, 0, 0.72), yel, pc, 0.12))
P(sets2.box("bus25_roof", (2.3, 0.9, 0.08), (0, 0, 1.22), wht, pc, 0.04))
P(sets2.box("bus25_stripe", (2.42, 1.02, 0.07), (0, 0, 0.55), blk, pc, 0.02))
for j in range(5):
    for sy in (-1, 1): P(sets2.box(f"bus25_w{j}{sy}", (0.32, 0.02, 0.3), (-0.8 + j * 0.38, sy * 0.505, 0.92), win, pc, 0.03))
P(sets2.box("bus25_wind", (0.02, 0.86, 0.36), (-1.205, 0, 0.92), win, pc, 0.03))
for sy in (-1, 1):
    P(sets2.sph(f"bus25_hl{sy}", 0.07, (-1.21, sy * 0.33, 0.48), lite, pc, seg=12, scale=(0.4, 1, 1)))
    for sx in (-0.75, 0.75):
        w = P(sets2.cyl(f"bus25_wh{sx}{sy}", 0.2, 0.12, (sx, sy * 0.48, 0.2), blk, pc, 24, rot=(math.radians(90), 0, 0)))
    # rocket boosters on both sides
    P(sets2.cyl(f"bus25_boost{sy}", 0.16, 1.1, (0.35, sy * 0.66, 0.75), wht, pc, 24, rot=(0, math.radians(90), 0)))
    P(sets2.sph(f"bus25_nose{sy}", 0.16, (-0.2, sy * 0.66, 0.75), red, pc, seg=16, scale=(1.6, 1, 1)))
    P(sets2.cyl(f"bus25_noz{sy}", 0.12, 0.14, (0.95, sy * 0.66, 0.75), blk, pc, 20, rot=(0, math.radians(90), 0)))
    for k in range(2):
        P(sets2.box(f"bus25_fin{sy}{k}", (0.3, 0.03, 0.2), (0.75, sy * (0.66 + 0.12), 0.75 + (k - 0.5) * 0.2), red, pc, 0.01))
FLAMES = []
for sy in (-1, 1):
    fl = P(sets2.sph(f"bus25_flame{sy}", 0.13, (1.22, sy * 0.66, 0.75), flm, pc, seg=14, scale=(2.6, 1, 1)))
    FLAMES.append(fl)
P(sets2.cyl("bus25_sign", 0.18, 0.04, (0, 0, 1.3), red, pc, 20))
BX, BY = O.x + 3.0, O.y + 2.0
YAW = math.radians(-35)   # nose points toward camera-left so the side windows + boosters read
def bkey(f, x, y, z, yaw=YAW, roll=0.0):
    BUS.location = (x, y, z); BUS.rotation_euler = (roll, 0, yaw)
    BUS.keyframe_insert("location", frame=max(1, int(f))); BUS.keyframe_insert("rotation_euler", frame=max(1, int(f)))
def flames(f, on):
    for fl in FLAMES:
        fl.scale = (2.6, 1, 1) if on else (0.01, 0.01, 0.01); fl.keyframe_insert("scale", frame=max(1, int(f)))
SKY = (BX + 6, BY + 26, 16)
intro = sect("Intro"); verse = sect("Verse"); pre = sect("Pre-Chorus"); ch = sect("Chorus"); br = sect("Bridge"); out = sect("Outro")
v1, v2 = verse[:4], verse[4:8]
fi0 = F(intro[0]["t0"]) if intro else 1
# intro: bus drops in from the sky and lands
bkey(1, *SKY); flames(1, True)
bkey(fi0 + 10, *SKY)
bkey(fi0 + 100, BX, BY, 0.9); bkey(fi0 + 130, BX, BY, 0.0); flames(fi0 + 128, True); flames(fi0 + 138, False)
vfx.emitter("dust25a", (BX, BY, 0.05), pc, 260, fi0 + 126, fi0 + 140, 40, (0.85, 0.8, 0.95), size=0.05, vel_rand=1.6, gravity=-0.05, strength=1.0, radius=0.8)
# pre-chorus "Engines rumble, up we go": shake, then lift and hover through the first chorus
fp0 = F(pre[0]["t0"]) if pre else F(ch[0]["t0"]) - 96
bkey(fp0, BX, BY, 0.0); flames(fp0, False); flames(fp0 + 6, True)
for k in range(1, 16):
    bkey(fp0 + k * 3, BX + 0.03 * (-1) ** k, BY, 0.0 + 0.02 * (k % 2))
fl0 = fp0 + 50
bkey(fl0, BX, BY, 0.0)
vfx.emitter("smoke25a", (BX + 0.6, BY + 0.6, 0.2), pc, 400, fp0 + 6, fl0 + 40, 60, (0.9, 0.88, 0.95), size=0.08, vel_rand=1.0, gravity=-0.1, strength=1.0, radius=0.5)
c_end = F(ch[3]["t1"]) if len(ch) >= 4 else fl0 + 500
hov = (BX - 0.4, BY + 1.0, 3.2)
bkey(fl0 + 60, *hov)
f = fl0 + 60; ph = 0
while f < c_end - 40:
    f += 24; ph += 1
    bkey(f, hov[0] + 0.25 * math.sin(ph * 0.9), hov[1], hov[2] + 0.18 * math.sin(ph * 1.3), YAW + 0.08 * math.sin(ph * 0.7), 0.05 * math.sin(ph))
bkey(c_end + 20, BX, BY, 0.4); bkey(c_end + 40, BX, BY, 0.0); flames(c_end + 40, True); flames(c_end + 48, False)
# star streaks while flying (zoom zoom zoom)
for i, l in enumerate(ch):
    if "zoom" in l["text"].lower():
        f0 = F(l["t0"])
        vfx.emitter(f"streak25_{i}", (O.x, O.y + 10, 4.0), pc, 500, f0, f0 + 70, 18, (1, 1, 0.9), size=0.02, vel_obj=(0, -14, 0), vel_rand=0.5, gravity=0.0, strength=8.0, radius=6.0)
S["cams"]["insert:bus"] = ((BX - 3.0, BY - 3.6, 1.6), (BX, BY, 1.0), 28)
# ---------------- verse 2: planets pop into the sky ----------------
def planet(name, r, loc, colr, stripes=None, ring=False):
    g = bpy.data.objects.new(name, None); pc.objects.link(g); g.location = loc
    s = sets2.sph(name + "_ball", r, (0, 0, 0), sets2.M(name + "_m", colr, 0.6, emit=colr, emit_str=0.35), pc, seg=40); s.parent = g
    if stripes:
        for j, (dz, c2) in enumerate(stripes):
            b = sets2.cyl(f"{name}_st{j}", r * math.sqrt(max(0.05, 1 - dz * dz)) * 1.005, r * 0.12, (0, 0, dz * r), sets2.M(f"{name}_st{j}m", c2, 0.6, emit=c2, emit_str=0.35), pc, 48, bevel=0)
            b.parent = g
    if ring:
        rg = sets2.cyl(name + "_ring", r * 2.0, r * 0.03, (0, 0, 0), sets2.M(name + "_ringm", (1.0, 0.85, 0.6), 0.5, emit=(1, 0.8, 0.5), emit_str=0.5), pc, 64, bevel=0)
        hole = sets2.cyl(name + "_ringh", r * 1.3, r * 0.1, (0, 0, 0), sets2.M(name + "_ringhm", (0, 0, 0), 1.0), pc, 64, bevel=0)
        mod = rg.modifiers.new("hole", "BOOLEAN"); mod.object = hole; mod.operation = "DIFFERENCE"; hole.hide_render = True; hole.hide_viewport = True
        rg.parent = g; rg.rotation_euler = (math.radians(70), math.radians(18), 0)
    return g
PL = [planet("mars25", 2.2, (O.x - 7, O.y + 48, 13), (0.95, 0.3, 0.15)),
      planet("saturn25", 2.6, (O.x + 3, O.y + 58, 19), (0.98, 0.8, 0.45), ring=True),
      planet("jupiter25", 4.0, (O.x + 14, O.y + 62, 14), (0.95, 0.75, 0.55), stripes=[(-0.5, (0.8, 0.45, 0.25)), (0.0, (1.0, 0.9, 0.75)), (0.45, (0.75, 0.4, 0.2))])]
for j, g in enumerate(PL):
    f0 = F(v2[min(j, len(v2) - 1)]["t0"]) if v2 else F(_LN[11]["t0"])
    key_vis(g, 1, False); key_vis(g, f0, True)
    g.scale = (0.01, 0.01, 0.01); g.keyframe_insert("scale", frame=f0)
    g.scale = (1.15, 1.15, 1.15); g.keyframe_insert("scale", frame=f0 + 10)
    g.scale = (1, 1, 1); g.keyframe_insert("scale", frame=f0 + 16)
    vfx.emitter(f"pop25_{j}", tuple(g.location), pc, 300, f0, f0 + 6, 30, (1, 0.95, 0.7), size=0.15, vel_rand=6.0, gravity=0.0, strength=6.0, radius=1.0)
    for ff in range(f0, END, 48):
        g.rotation_euler = (0, 0, (ff - f0) / 400.0); g.keyframe_insert("rotation_euler", frame=ff)
# ---------------- little green friends by the dome house ----------------
HX, HY = S["house"]
am = sets2.M("alien25", (0.4, 0.95, 0.35), 0.15, coat=1.0, emit=(0.2, 0.8, 0.2), emit_str=0.25)
ew = sets2.M("alien25_ew", (1, 1, 1), 0.3); ep = sets2.M("alien25_ep", (0.05, 0.02, 0.15), 0.2)
ALI = []
for i, (dx, dy, sc) in enumerate([(1.2, -1.6, 1.0), (2.0, -1.1, 0.8), (0.4, -1.9, 0.9)]):
    a = bpy.data.objects.new(f"alien25_{i}", None); pc.objects.link(a)
    sets2.sph(f"alien25_{i}_b", 0.3, (0, 0, 0.3), am, pc, scale=(1, 0.9, 1.15), seg=24).parent = a
    sets2.sph(f"alien25_{i}_e", 0.09, (0, -0.24, 0.45), ew, pc, seg=14).parent = a
    sets2.sph(f"alien25_{i}_p", 0.045, (0, -0.31, 0.45), ep, pc, seg=10).parent = a
    sets2.sph(f"alien25_{i}_m", 0.05, (0, -0.27, 0.27), ep, pc, scale=(1.3, 0.3, 0.5), seg=10).parent = a
    sets2.cyl(f"alien25_{i}_ant", 0.01, 0.2, (0, 0, 0.72), am, pc, 8).parent = a
    sets2.sph(f"alien25_{i}_ab", 0.04, (0, 0, 0.83), sets2.M("alien25_ab", (1, 0.9, 0.2), 0.3, emit=(1, 0.85, 0.2), emit_str=3.0), pc, seg=10).parent = a
    arm = bpy.data.objects.new(f"alien25_{i}_armp", None); pc.objects.link(arm); arm.parent = a; arm.location = (0.3, 0, 0.35)
    sets2.sph(f"alien25_{i}_arm", 0.06, (0.06, 0, 0.1), am, pc, scale=(0.8, 0.8, 1.8), seg=12).parent = arm
    a.location = (HX + dx, HY + dy, 0); a.scale = (sc, sc, sc); a.rotation_euler = (0, 0, math.radians(20 - 15 * i))
    ALI.append((a, arm))
fa = F(v2[2]["t0"]) if len(v2) >= 3 else F(_LN[13]["t0"])
for i, (a, arm) in enumerate(ALI):
    key_vis(a, 1, False); key_vis(a, fa + i * 6, True)
    z0 = a.location.z
    a.location.z = -0.9; a.keyframe_insert("location", frame=fa + i * 6)
    a.location.z = z0 + 0.15; a.keyframe_insert("location", frame=fa + i * 6 + 10)
    a.location.z = z0; a.keyframe_insert("location", frame=fa + i * 6 + 16)
    for ff in range(fa + i * 6, END, 8):
        arm.rotation_euler = (0, math.radians(-25 if (ff // 8) % 2 else 25), 0); arm.keyframe_insert("rotation_euler", frame=ff)
    for ff in range(fa + i * 6 + 16, END, 20):
        a.location.z = z0 + (0.08 if (ff // 20) % 2 else 0.0); a.keyframe_insert("location", frame=ff)
S["cams"]["insert:aliens"] = ((HX + 2.6, HY - 4.6, 1.0), (HX + 1.2, HY - 1.5, 0.5), 32)
# ---------------- bridge: fly home, outro: landing ----------------
if len(br) >= 3:
    fb = F(br[2]["t0"])
    bkey(fb, BX, BY, 0.0); flames(fb, False); flames(fb + 6, True)
    bkey(fb + 40, BX, BY, 1.2, YAW, 0.0)
    bkey(fb + 90, BX + 2.0, BY + 6, 5.0, YAW + math.radians(60), 0.25)
    bkey(fb + 150, *SKY, YAW + math.radians(90))
    vfx.emitter("smoke25b", (BX + 0.6, BY + 0.6, 0.2), pc, 400, fb + 6, fb + 60, 60, (0.9, 0.88, 0.95), size=0.08, vel_rand=1.0, gravity=-0.1, strength=1.0, radius=0.5)
    fo = F(out[0]["t0"]) if out else F(_LN[-1]["t0"])
    bkey(fo - 60, *SKY); bkey(fo + 30, BX, BY, 0.8); bkey(fo + 54, BX, BY, 0.0)
    flames(fo + 52, True); flames(fo + 60, False)
    vfx.emitter("dust25b", (BX, BY, 0.05), pc, 260, fo + 52, fo + 64, 40, (0.85, 0.8, 0.95), size=0.05, vel_rand=1.6, gravity=-0.05, strength=1.0, radius=0.8)
# final chorus confetti + sparkles
fc = [l for l in ch[4:]] if len(ch) > 4 else ch[-1:]
if fc:
    f0 = F(fc[0]["t0"])
    vfx.emitter("conf25", (O.x, O.y + 0.5, 4.0), pc, 700, f0, f0 + 90, 70, (1.0, 0.5, 0.8), size=0.03, vel_rand=1.5, gravity=0.4, strength=4.0, radius=3.0)
    vfx.emitter("spark25", (O.x, O.y + 0.5, 2.6), pc, 300, f0, f0 + 60, 30, (1, 0.95, 0.6), size=0.02, vel_rand=1.5, gravity=0.0, strength=6.0, radius=2.0)
for fc_ in BUS.animation_data.action.fcurves if BUS.animation_data and BUS.animation_data.action else []:
    for kp in fc_.keyframe_points: kp.interpolation = "BEZIER"
print("props_song25 ok; bus lift", fl0, "chorus end", c_end, "aliens", fa)
