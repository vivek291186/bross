# Song 55 (Twinkle Lights, One by One!, fireside): a big Christmas tree stands left of the kids. On every counting chorus the
# ten big coloured bulbs light up ONE BY ONE exactly on the sung numbers (from Suno's word timings). On "Lights go off" they all
# go dark, and each clap/stamp brings them back. On "THREE! Surprise!" the gold star on top bursts with sparkles and confetti falls.
import json, math, re
import propkit as pk; pk.init(F, sets2, vfx)
_A = json.load(open("/mnt/user-data/uploads/Downloads/s55_align.json")); W = _A["words"]; _LN = pk.lines(55)
S = SETS["fireside"]; O = S["origin"]; pc = sets2.col("props")
TX, TY = O.x - 2.9, O.y + 1.7
T = pk.empty("tr55", (TX, TY, 0), pc)
green = sets2.M("tr55_g", (0.08, 0.42, 0.18), 0.85, bump=0.6, bump_scale=120); trunk = sets2.M("tr55_t", (0.35, 0.2, 0.1), 0.8)
sets2.cyl("tr55_trunk", 0.12, 0.4, (TX, TY, 0.2), trunk, pc, 12).parent = T
for k, (r, z, h) in enumerate([(0.95, 0.4, 0.9), (0.75, 0.95, 0.8), (0.52, 1.45, 0.7), (0.3, 1.9, 0.55)]):
    o = sets2.cyl(f"tr55_l{k}", r, h, (TX, TY, z + h / 2), green, pc, 24)
    bpy.context.view_layer.objects.active = o
    for v in o.data.vertices:
        if v.co.z > 0: v.co.x *= 0.05; v.co.y *= 0.05
    o.parent = T
gold = sets2.M("tr55_star", (1.0, 0.8, 0.2), 0.3, emit=(1.0, 0.75, 0.2), emit_str=2.0)
STAR = sets2.sph("tr55_starb", 0.13, (TX, TY, 2.55), gold, pc, seg=6, scale=(1, 0.4, 1)); STAR.parent = T
COLS = [(1, 0.2, 0.25), (0.2, 0.55, 1), (1, 0.85, 0.2), (0.25, 0.9, 0.35), (1, 0.45, 0.1), (0.8, 0.3, 1), (0.2, 0.9, 0.9), (1, 0.4, 0.7), (1, 1, 1), (1, 0.75, 0.2)]
BULBS = []
for k in range(10):
    z = 0.55 + k * 0.17; rr = 0.85 * (1 - (z - 0.4) / 2.2) + 0.05; a = k * 2.3
    m = sets2.M(f"tr55_b{k}", COLS[k], 0.3, emit=COLS[k], emit_str=0.0)
    b = sets2.sph(f"tr55_bulb{k}", 0.075, (TX + math.cos(a) * rr, TY - abs(math.sin(a)) * rr - 0.05, z), m, pc, seg=12); b.parent = T
    BULBS.append(m)
def bulb(k, f, on):
    n = BULBS[k].node_tree.nodes.get("Principled BSDF"); inp = n.inputs.get("Emission Strength")
    inp.default_value = 9.0 if on else 0.0; inp.keyframe_insert("default_value", frame=max(1, f))
for k in range(10): bulb(k, 1, False)
NUM = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
def clean(w): return re.sub(r"[^a-z]", "", re.sub(r"\[[^\]]*\]", "", w.lower()))
# counting runs: a run of words one..ten in order -> light bulbs; reset all bulbs just before each run
i = 0; runs = 0
while i < len(W):
    if clean(W[i]["word"]) == "one" and i + 1 < len(W) and clean(W[i + 1]["word"]) == "two":
        f0 = F(W[i]["start_s"]); [bulb(k, f0 - 3, False) for k in range(10)]
        k = 0; j = i
        while j < len(W) and k < 10 and clean(W[j]["word"]) == NUM[k]:
            bulb(k, F(W[j]["start_s"]) - 1, False); bulb(k, F(W[j]["start_s"]) + 1, True); k += 1; j += 1
        runs += 1; i = j
    else: i += 1
# lights go off, claps bring them back (Verse 2)
off = pk.having(_LN, "Lights go off")
if off:
    fo = F(off[0]["t0"]) + 12
    for k in range(10): bulb(k, fo - 1, True); bulb(k, fo, False)
    claps = [w for w in W if clean(w["word"]) in ("clap", "stamp") and w["start_s"] > off[0]["t0"]][:10]
    for k, w in enumerate(claps): bulb(k, F(w["start_s"]), False); bulb(k, F(w["start_s"]) + 2, True)
# surprise: star burst + confetti
sp = pk.having(_LN, "Surprise")
if sp:
    fs = F(sp[0]["t1"]) - 10
    n = gold.node_tree.nodes.get("Principled BSDF").inputs.get("Emission Strength")
    n.default_value = 2.0; n.keyframe_insert("default_value", frame=fs - 1); n.default_value = 25.0; n.keyframe_insert("default_value", frame=fs + 3)
    n.default_value = 6.0; n.keyframe_insert("default_value", frame=fs + 30)
    pk.spin(STAR, fs, fs + 24, 1.0)
    pk.burst("tr55_burst", (TX, TY, 2.55), pc, fs, (1.0, 0.85, 0.3), n=220)
    pk.confetti("tr55_conf", (O.x, O.y), pc, fs, F(_LN[-1]["t1"]))
    for k in range(10): bulb(k, fs, True)
S["cams"]["insert:tree"] = ((TX + 1.9, O.y - 1.2, 1.5), (TX, TY, 1.25), 26)
print("props55 ok runs", runs)
