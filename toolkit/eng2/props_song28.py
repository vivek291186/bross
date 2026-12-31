# Song 28 (The Picnic Ant Parade, story song, picnic meadow): a line of cartoon ants appears on "a line of tiny ants",
# marches from the picnic blanket to a sandy ant hill and back in a loop (the leader carries a big cookie), the kids
# share: a little plate of crumbs appears by the ant hill on the bridge with sparkles; confetti on the final chorus.
import json
_LN = json.load(open("/mnt/user-data/outputs/song28/lines.json"))["lines"]
S = SETS["picnic"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def sect(n): return [l for l in _LN if l["sect"] == n]
v1_28 = sect("Verse"); ch28 = sect("Chorus"); v2_28 = sect("Verse2"); br28 = sect("Bridge"); out28 = sect("Outro")
END28 = F(_LN[-1]["t1"]) + 100
# ant hill
AHX, AHY = O.x + 2.7, O.y + 0.9
sand = sets2.M("hill28", (0.82, 0.66, 0.42), 0.95, bump=0.6, bump_scale=30)
sets2.sph("anthill28", 0.45, (AHX, AHY, 0.0), sand, pc, seg=24, scale=(1, 1, 0.55))
sets2.cyl("anthill28_hole", 0.07, 0.02, (AHX, AHY, 0.245), sets2.M("hole28", (0.1, 0.07, 0.04), 0.9), pc, 16, bevel=0)
# path: blanket corner -> ant hill -> back (closed loop)
P28 = [(O.x + 0.9, O.y - 0.75), (O.x + 1.4, O.y - 0.4), (O.x + 1.8, O.y + 0.05), (O.x + 2.3, O.y + 0.45), (AHX - 0.25, AHY - 0.15),
       (AHX + 0.15, AHY - 0.35), (O.x + 2.5, O.y - 0.05), (O.x + 2.0, O.y - 0.45), (O.x + 1.4, O.y - 0.85)]
seglen = [math.dist(P28[i], P28[(i + 1) % len(P28)]) for i in range(len(P28))]; TOT = sum(seglen)
def at(d):
    d %= TOT
    for i, L in enumerate(seglen):
        if d <= L:
            a, b = P28[i], P28[(i + 1) % len(P28)]; t = d / L
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), math.atan2(b[1] - a[1], b[0] - a[0])
        d -= L
    return P28[0], 0.0
blk = sets2.M("ant28", (0.06, 0.04, 0.03), 0.35, coat=0.6)
eyew = sets2.M("ant28_eye", (1, 1, 1), 0.3)
ANTS = []
for k in range(14):
    a = bpy.data.objects.new(f"ant28_{k}", None); pc.objects.link(a)
    for j, (x, r) in enumerate([(-0.07, 0.045), (0.0, 0.03), (0.065, 0.038)]):
        sets2.sph(f"ant28_{k}_s{j}", r, (x, 0, 0.05), blk, pc, seg=10, scale=(1.3 if j == 0 else 1, 1, 1)).parent = a
    for s_ in (-1, 1):
        sets2.sph(f"ant28_{k}_e{s_}", 0.012, (0.095, s_ * 0.017, 0.065), eyew, pc, seg=6).parent = a
        for j in (-1, 0, 1):
            lg = sets2.cyl(f"ant28_{k}_l{s_}{j}", 0.004, 0.08, (j * 0.025, s_ * 0.035, 0.03), blk, pc, 6, rot=(s_ * 1.0, 0, 0)); lg.parent = a
        sets2.cyl(f"ant28_{k}_ant{s_}", 0.003, 0.07, (0.11, s_ * 0.015, 0.1), blk, pc, 6, rot=(s_ * 0.5, 0.6, 0)).parent = a
    a.scale = (1.6, 1.6, 1.6)
    ANTS.append(a)
# leader carries a cookie
ck = sets2.cyl("ant28_cookie", 0.07, 0.02, (0.0, 0, 0.14), sets2.M("cookie28", (0.78, 0.52, 0.25), 0.7), pc, 20)
ck.parent = ANTS[0]
for j in range(4): sets2.sph(f"ant28_chip{j}", 0.012, (0.03 * math.cos(j * 1.6), 0.03 * math.sin(j * 1.6), 0.152), sets2.M("chip28", (0.25, 0.12, 0.05), 0.5), pc, seg=6).parent = ANTS[0]
fa = F(v1_28[3]["t0"]) - 12 if len(v1_28) > 3 else F(_LN[4]["t0"])
SPEED = 0.55 / 24.0   # m per frame
for k, a in enumerate(ANTS):
    key_vis(a, 1, False); key_vis(a, fa + k * 3, True)
    for f in range(fa, END28, 4):
        d = (f - fa) * SPEED - k * 0.26
        if d < 0: (x, y), h = P28[0], 0.6
        else: (x, y), h = at(d)
        a.location = (x, y, 0.0 + 0.012 * abs(math.sin(f * 0.9 + k))); a.rotation_euler = (0, 0, h)
        a.keyframe_insert("location", frame=f); a.keyframe_insert("rotation_euler", frame=f)
# shared crumbs plate on the bridge
fb = F(br28[0]["t0"]) if br28 else F(_LN[-8]["t0"])
plate = sets2.cyl("plate28", 0.2, 0.02, (AHX - 0.6, AHY - 0.55, 0.012), sets2.M("plate28m", (1, 1, 1), 0.3, coat=0.6), pc, 32)
CR = [plate]
for j in range(9):
    CR.append(sets2.sph(f"crumb28_{j}", 0.025, (AHX - 0.6 + 0.12 * math.cos(j * 0.7), AHY - 0.55 + 0.12 * math.sin(j * 0.7), 0.035), sets2.M("cookie28", (0.78, 0.52, 0.25), 0.7), pc, seg=8, scale=(1, 1, 0.6)))
for o in CR: key_vis(o, 1, False); key_vis(o, fb + 6, True)
vfx.emitter("share28", (AHX - 0.6, AHY - 0.55, 0.3), pc, 200, fb + 6, fb + 40, 30, (1, 0.9, 0.5), size=0.02, vel_rand=1.2, gravity=0.0, strength=6.0, radius=0.3)
fc28 = ch28[4:5] + out28[:1]
for j, l in enumerate(fc28):
    f0 = F(l["t0"])
    vfx.emitter(f"conf28_{j}", (O.x, O.y + 0.3, 3.6), pc, 700, f0, f0 + 80, 70, (1.0, 0.4, 0.4), size=0.03, vel_rand=1.5, gravity=0.4, strength=4.0, radius=3.0)
S["cams"]["insert:ants"] = ((O.x + 1.15, O.y - 0.45, 0.75), (O.x + 2.1, O.y + 0.35, 0.02), 30)
S["cams"]["insert:anthill"] = ((AHX - 1.4, O.y - 0.4, 0.9), (AHX - 0.3, AHY - 0.3, 0.1), 30)
print("props_song28 ok; ants", fa, "share", fb)
