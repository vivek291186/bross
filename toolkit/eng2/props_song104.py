# Song 104 (A to Z Animal Parade, circus big top, marching band): the podium drums bounce on every "A to Z, march with me!"
# and the star balls roll on "Left foot, right foot". Each animal's big glowing letter pops up over the ring when it is sung
# (A alligator, B bear, C cat, D dog, E elephant, F frog, G giraffe, Z zebra) and the last one stays until the next arrives;
# X, Y, Z pop up one by one on "X, Y, Z... the end of the line"; confetti rains on "Everybody... SALUTE!".
import math, bpy
import propkit as pk; pk.init(F, sets2, vfx)
_LN = pk.lines(104); S = SETS["circus"]; O = S["origin"]; pc = sets2.col("props")
END = F(_LN[-1]["t1"]) + 100
for l in pk.having(_LN, "march with me"):
    for k, p in enumerate(S["pods"]): pk.hop(p, l, 0.12, 10 + k % 2)
for l in pk.having(_LN, "left foot, right foot"):
    for k, bl in enumerate(S["balls"]): pk.spin(bl, F(l["t0"]), F(l["t1"]), 1.0 if k else -1.0, 1)
cols = [(1, 0.3, 0.3), (1, 0.6, 0.2), (1, 0.9, 0.25), (0.35, 0.85, 0.4), (0.3, 0.6, 1.0), (0.7, 0.45, 1.0)]
def show(t, f_in, f_out, s=1.0):
    pk.vis(t, f_in, True); pk.kscale(t, f_in, 0.01); pk.kscale(t, f_in + 6, s * 1.2); pk.kscale(t, f_in + 9, s)
    pk.kscale(t, f_out, s); pk.kscale(t, f_out + 6, 0.01); pk.vis(t, f_out + 7, False)
seq = [("a is alligator", "A"), ("b is bear", "B"), ("c is cat", "C"), ("d is dog", "D"), ("e is elephant", "E"), ("f is frog", "F"), ("g is giraffe", "G"), ("zebra", "Z")]
hits = []
for key, ch in seq:
    h = [l for l in pk.having(_LN, key) if l["sect"] != "Intro"]
    if h: hits.append((F(h[0]["t0"]), F(h[0]["t1"]), ch))
for i, (a, b, ch) in enumerate(hits):
    m = sets2.M(f"lt104_{i}", cols[i % 6], 0.4, emit=cols[i % 6], emit_str=3.0)
    t = pk.text3d(f"lt104_{i}", ch, (O.x, O.y + 1.5, 2.6), m, pc, size=1.3, extrude=0.1); pk.vis(t, 1, False)
    show(t, a, b + 4); pk.spin(t, a, b, 1.0, 2)
xyz = pk.having(_LN, "x, y, z")
if xyz:
    a, b = F(xyz[0]["t0"]), F(xyz[0]["t1"])
    for k, ch in enumerate("XYZ"):
        m = sets2.M(f"xyz104_{k}", cols[k + 3], 0.4, emit=cols[k + 3], emit_str=3.0)
        t = pk.text3d(f"xyz104_{k}", ch, (O.x - 1.6 + 1.6 * k, O.y + 1.5, 2.5), m, pc, size=0.9, extrude=0.08); pk.vis(t, 1, False)
        show(t, a + int((b - a) * k / 3), b + 30)
sl = pk.having(_LN, "salute")
if sl: pk.confetti("cf104", (O.x, O.y - 0.5), pc, F(sl[0]["t0"]), END - 40)
print("props104 ok")
