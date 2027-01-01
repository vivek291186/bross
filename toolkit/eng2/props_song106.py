# Song 106 (Big Feelings Song, cloud land, pop ballad): glowing words pop up above the kids: HAPPY, SAD, ANGRY, CALM one by one
# on each "Happy, sad, angry, calm"; the single feeling pops up big on its verse line. A soft glowing "breath ball" swells on
# "breathe in" and shrinks on "breathe out". A flower and a candle pop up on "Smell the flower, blow the candle" and the flame
# goes out. The rainbow glows brighter and the floating islands bob on every "Big feelings come and go".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(106); S = SETS["cloudland"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
COL = {"HAPPY": (1.0, 0.85, 0.2), "SAD": (0.35, 0.6, 1.0), "ANGRY": (1.0, 0.3, 0.25), "CALM": (0.35, 0.9, 0.5)}
W = {}
for i, (w_, c_) in enumerate(COL.items()):
    m = sets2.M(f"fw106_{w_}", c_, 0.4, emit=c_, emit_str=2.5)
    W[w_] = [pk.text3d(f"fw106_{w_}_{k}", w_, ((O.x - 1.65 + 1.1 * i) if k == 0 else O.x, O.y + 0.9, 2.25 if k == 0 else 2.15), m, pc,
                       size=0.34 if k == 0 else 0.7, extrude=0.05) for k in range(2)]
    for t in W[w_]: pk.vis(t, 1, False)
def show(t, f_in, f_out):
    pk.vis(t, f_in, True); pk.kscale(t, f_in, 0.01); pk.kscale(t, f_in + 6, 1.15); pk.kscale(t, f_in + 9, 1.0)
    pk.kscale(t, f_out, 1.0); pk.kscale(t, f_out + 6, 0.01); pk.vis(t, f_out + 7, False)
for l in pk.having(_LN, "happy, sad, angry, calm"):
    a, b = F(l["t0"]), F(l["t1"])
    for i, w_ in enumerate(COL): show(W[w_][0], a + int((b - a) * i / 4), b + 30)
for key, w_ in (("when i'm happy", "HAPPY"), ("when i'm sad", "SAD"), ("when i'm angry", "ANGRY"), ("i feel calm", "CALM")):
    h = pk.having(_LN, key)
    if h: show(W[w_][1], F(h[0]["t0"]), F(h[0]["t1"]) + 4)
ball = sets2.sph("br106", 0.22, (O.x + 2.3, O.y - 0.3, 1.35), sets2.M("br106_m", (0.7, 0.9, 1.0), 0.2, emit=(0.6, 0.85, 1.0), emit_str=1.6, alpha=0.75), pc, seg=24)
pk.kscale(ball, 1, 0.6)
for l in pk.having(_LN, "breathe in slow", "in... and out"):
    a, b = F(l["t0"]), F(l["t1"]); m_ = (a + b) // 2
    pk.kscale(ball, a, 0.6); pk.kscale(ball, m_, 1.5); pk.kscale(ball, b, 0.6)
fx, fy = O.x - 0.55, O.y - 2.0
fl = pk.empty("fl106", (fx, fy, 0.0), pc)
sets2.cyl("fl106_st", 0.012, 0.5, (0, 0, 0.25), sets2.M("fl106_s", (0.2, 0.6, 0.2), 0.7), pc, 8).parent = fl
for k in range(6):
    an = k / 6 * 2 * math.pi
    sets2.sph(f"fl106_p{k}", 0.05, (0.06 * math.cos(an), 0.0, 0.52 + 0.06 * math.sin(an)), sets2.M("fl106_pm", (1.0, 0.45, 0.7), 0.5), pc, seg=10, scale=(1, 0.4, 1)).parent = fl
sets2.sph("fl106_c", 0.035, (0, -0.01, 0.52), sets2.M("fl106_cm", (1, 0.85, 0.2), 0.5), pc, seg=10).parent = fl
cd = pk.empty("cd106", (O.x + 0.55, fy, 0.0), pc)
sets2.cyl("cd106_b", 0.05, 0.3, (0, 0, 0.15), sets2.M("cd106_m", (1, 0.95, 0.85), 0.6), pc, 16).parent = cd
flame = sets2.sph("cd106_f", 0.03, (0, 0, 0.34), sets2.M("cd106_fm", (1, 0.7, 0.2), 0.4, emit=(1.0, 0.65, 0.2), emit_str=12), pc, seg=10, scale=(1, 1, 1.8)); flame.parent = cd
sm = pk.having(_LN, "smell the flower")
pk.vis(fl, 1, False); pk.vis(cd, 1, False)
if sm:
    a, b = F(sm[0]["t0"]), F(sm[0]["t1"])
    pk.pop_in(fl, a - 6, 1.0); pk.pop_in(cd, a, 1.0)
    pk.kscale(flame, 1, 1.0); pk.kscale(flame, (a + b) // 2 + 6, 1.0); pk.kscale(flame, (a + b) // 2 + 12, 0.01); pk.vis(flame, (a + b) // 2 + 13, False)
    pk.pop_out(fl, b + 36, 1.0); pk.pop_out(cd, b + 36, 1.0)
for l in pk.having(_LN, "come and go"):
    for t in S["rainbow"]:
        try: pk.glow_pulse(t.data.materials[0], l, 1.6, 4.5, 12)
        except Exception as e: print("rb", e); break
    for k, isl in enumerate(S["isles"]): pk.hop(isl, l, 0.25, 14 + k * 2)
print("props106 ok")
