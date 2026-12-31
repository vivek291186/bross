# Story 52: SANTA'S LOST BELL (story + song mix across xmas -> snowpark -> treehouse -> fireside).
# A red SLEIGH with a sparkle trail flies over the village; a golden BELL tumbles down past the snowman and vanishes in a snow puff;
# a paper NOTE floats down; in the snow park ten SNOWBALLS pop up one by one on the counting song; in the treehouse the bell
# jingles beside the PUPPY, then rises up gleaming when it is found; at the fireside it waits on the post box, glows gold and
# flies up into the sky in a burst of sparkles; gold confetti and sparkles on the final song.
import json
from sets_xmas import _cone
_L52 = json.load(open("/mnt/user-data/outputs/story52/lines.json"))["lines"]
_T52 = json.load(open("/mnt/user-data/outputs/story52/timeline.json"))
pc52 = sets2.col("props")
def ln52(sub, after=0.0):
    for l in _L52:
        if sub.lower() in l["text"].lower() and l["t0"] >= after: return l
    raise KeyError(sub)
def kf52(o, f, loc=None, sc=None, rot=None):
    if loc is not None: o.location = loc; o.keyframe_insert("location", frame=max(1, f))
    if sc is not None: o.scale = (sc, sc, sc); o.keyframe_insert("scale", frame=max(1, f))
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=max(1, f))
gold52 = sets2.M("s52_gold", (1.0, 0.72, 0.15), 0.25, metal=0.9, emit=(1.0, 0.75, 0.2), emit_str=0.4)
def emis52(m, f, v):
    p = [n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0]
    p.inputs["Emission Strength"].default_value = v; p.inputs["Emission Strength"].keyframe_insert("default_value", frame=max(1, f))
def bell52(name):
    g = bpy.data.objects.new(name, None); pc52.objects.link(g)
    b = _cone(name + "_c", 0.16, 0.05, 0.22, (0, 0, 0.11), gold52, pc52); b.parent = g
    r = sets2.sph(name + "_r", 0.03, (0, 0, 0.24), gold52, pc52); r.parent = g
    cl = sets2.sph(name + "_k", 0.045, (0, 0, -0.01), gold52, pc52); cl.parent = g
    return g
def jingle52(o, f0, f1, amp=22):
    ff = f0
    while ff < f1:
        kf52(o, ff, rot=(0, math.radians(amp), 0)); kf52(o, ff + 4, rot=(0, math.radians(-amp), 0)); ff += 8
    kf52(o, f1 + 2, rot=(0, 0, 0))
sc52 = {s["set"]: s for s in _T52["scenes"]}

# ---------------- xmas: sleigh flight, falling bell, floating note ----------------
X = SETS["xmas"]; OX = X["origin"]
red52 = sets2.M("s52_sleigh", (0.85, 0.08, 0.08), 0.3, coat=0.6)
sl52 = bpy.data.objects.new("s52_sleigh", None); pc52.objects.link(sl52)
for nm_, sz_, lc_ in (("body", (0.9, 0.45, 0.32), (0, 0, 0.32)), ("back", (0.12, 0.45, 0.42), (-0.42, 0, 0.55)), ("front", (0.14, 0.45, 0.22), (0.44, 0, 0.42))):
    sets2.box("s52_sl_" + nm_, sz_, lc_, red52, pc52, 0.06).parent = sl52
for sy_ in (-0.2, 0.2):
    sets2.box(f"s52_run{sy_}", (1.15, 0.04, 0.04), (0.02, sy_, 0.08), gold52, pc52, 0.015).parent = sl52
    sets2.box(f"s52_runt{sy_}", (0.04, 0.04, 0.22), (0.56, sy_, 0.18), gold52, pc52, 0.015).parent = sl52
sacks52 = sets2.sph("s52_sack", 0.2, (-0.15, 0, 0.6), sets2.M("s52_sackm", (0.55, 0.35, 0.2), 0.8), pc52); sacks52.parent = sl52
l_wh = ln52("whoosh"); f0 = F(l_wh["t0"]) - 6; f1 = F(l_wh["t1"]) + 30
kf52(sl52, 1, loc=(OX.x - 9, OX.y + 4.5, 5.2), sc=0.0)
kf52(sl52, f0 - 1, sc=0.0); kf52(sl52, f0, loc=(OX.x - 7.5, OX.y + 4.5, 5.0), sc=1.0)
kf52(sl52, f1, loc=(OX.x + 7.5, OX.y + 4.5, 5.6)); kf52(sl52, f1 + 1, sc=0.0)
for fc in sl52.animation_data.action.fcurves:
    if fc.data_path == "location":
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
trail52 = vfx.emitter("s52_trail", (0, 0, 0), pc52, 600, f0, f1, 40, (1.0, 0.9, 0.5), size=0.03, vel_rand=0.15, gravity=0.05, strength=0.5, radius=0.05)
trail52.parent = sl52; trail52.location = (-0.6, 0, 0.3)
# bell falls past the snowman and disappears in a snow puff
sm = X["snowman"]; SXY = sm.matrix_world.translation
bx52 = bell52("s52_bell_x")
l_ting = ln52("ting-a-ling"); l_plop = ln52("plop")
fa, fb = F(l_ting["t0"]), F(l_plop["t0"]) + 4
kf52(bx52, 1, loc=(SXY.x + 0.8, SXY.y - 0.2, 6.0), sc=0.0)
kf52(bx52, fa - 1, sc=0.0); kf52(bx52, fa, loc=(SXY.x + 0.8, SXY.y - 0.2, 4.0), sc=1.4)
kf52(bx52, fb, loc=(SXY.x + 0.75, SXY.y - 0.2, 0.15))
jingle52(bx52, fa, fb, 30)
kf52(bx52, fb + 10, sc=1.4); kf52(bx52, fb + 14, sc=0.0)
vfx.emitter("s52_puff", (SXY.x + 0.75, SXY.y - 0.2, 0.2), pc52, 160, fb, fb + 5, 30, (1, 1, 1), size=0.05, vel_rand=0.9, gravity=0.4, strength=1.5, radius=0.1)
# note floats down to Aarav
note52 = sets2.box("s52_note", (0.32, 0.22, 0.01), (0, 0, 0), sets2.M("s52_paper", (1, 0.98, 0.9), 0.6), pc52, 0.002)
l_note = ln52("note floats"); fn0, fn1 = F(l_note["t0"]), F(ln52("Aarav reads")["t1"])
kf52(note52, 1, loc=(OX.x - 0.8, OX.y - 0.6, 4.5), sc=0.0)
kf52(note52, fn0 - 1, sc=0.0); kf52(note52, fn0, loc=(OX.x - 0.4, OX.y - 0.6, 3.6), sc=1.0, rot=(0.3, 0, 0))
kf52(note52, fn0 + 30, loc=(OX.x - 1.0, OX.y - 0.7, 2.4), rot=(-0.4, 0.3, 0.5))
kf52(note52, fn1, loc=(OX.x - 0.8, OX.y - 0.75, 1.25), rot=(1.2, 0, 0))
kf52(note52, F(ln52("Love, Santa")["t1"]), sc=1.0); kf52(note52, F(ln52("Love, Santa")["t1"]) + 6, sc=0.0)
# soft snow over the whole village part
SNX = sc52["xmas"]; f = 1
while f < F(SNX["t1"]):
    vfx.emitter(f"s52_snowx{f}", (OX.x, OX.y - 0.5, 4.6), pc52, 600, f, min(F(SNX["t1"]), f + 240), 160, (1, 1, 1), size=0.025, vel_obj=(0, 0, -0.25), vel_rand=0.15, gravity=0.02, strength=0.6, radius=5.0)
    f += 240

# ---------------- snow park: ten snowballs pop up on the counts ----------------
P = SETS["snowpark"]; OP = P["origin"]
snow52 = sets2.M("s52_snowball", (0.97, 0.98, 1.0), 0.55)
balls52 = []
for i in range(10):
    b = sets2.sph(f"s52_ball{i}", 0.17, (OP.x - 2.7 + i * 0.6, OP.y - 2.1, 0.15), snow52, pc52)
    kf52(b, 1, sc=0.0); balls52.append(b)
cnt = [l for l in _L52 if l.get("sect", "").startswith("s2:Chorus")]
first5, second5 = [l for l in cnt if l["text"].startswith("One")], [l for l in cnt if l["text"].startswith("Six")]
def pops52(l, idx):
    d = (l["t1"] - l["t0"]) / 5
    for j, i in enumerate(idx):
        fp = F(l["t0"] + j * d); kf52(balls52[i], fp - 1, sc=0.0); kf52(balls52[i], fp + 3, sc=1.25); kf52(balls52[i], fp + 7, sc=1.0)
pops52(first5[0], range(5)); pops52(second5[0], range(5, 10))
for l in first5[1:] + second5[1:]:
    d = (l["t1"] - l["t0"]) / 5; base = 0 if l["text"].startswith("One") else 5
    for j in range(5):
        fp = F(l["t0"] + j * d); b = balls52[base + j]
        kf52(b, fp, loc=(b.location.x, b.location.y, 0.15)); kf52(b, fp + 4, loc=(b.location.x, b.location.y, 0.45)); kf52(b, fp + 9, loc=(b.location.x, b.location.y, 0.15))
SP = sc52["snowpark"]
for b in balls52: kf52(b, F(SP["t1"]) - 2, sc=1.0); kf52(b, F(SP["t1"]), sc=0.0)
f = F(SP["t0"])
while f < F(SP["t1"]):
    vfx.emitter(f"s52_snowp{f}", (OP.x, OP.y - 0.5, 4.6), pc52, 500, f, min(F(SP["t1"]), f + 240), 160, (1, 1, 1), size=0.025, vel_obj=(0, 0, -0.25), vel_rand=0.15, gravity=0.02, strength=0.6, radius=5.0)
    f += 240
hoo52 = ln52("Ten snowballs")
vfx.emitter("s52_hooray", (OP.x, OP.y - 0.6, 2.6), pc52, 700, F(hoo52["t0"]), F(hoo52["t0"]) + 10, 60, (0.6, 0.85, 1.0), size=0.035, vel_rand=1.6, gravity=0.6, strength=2.0, radius=0.3)

# ---------------- treehouse: bell beside the puppy, found and lifted ----------------
TH = SETS["treehouse"]; PUP = TH["puppy"].matrix_world.translation
bt52 = bell52("s52_bell_t")
ST = sc52["treehouse"]
kf52(bt52, 1, loc=(PUP.x + 0.45, PUP.y - 0.25, 0.02), sc=0.0)
kf52(bt52, F(ST["t0"]) - 1, sc=0.0); kf52(bt52, F(ST["t0"]), sc=1.3)
lg = ln52("the golden bell", after=ST["t0"]); lt_ = ln52("Ting-a-ling! He", after=ST["t0"])
jingle52(bt52, F(lg["t0"]), F(lt_["t1"]), 26)
lf = ln52("We found it", after=ST["t0"]); fF = F(lf["t0"])
emis52(gold52, 1, 0.4); emis52(gold52, fF - 1, 0.4); emis52(gold52, fF + 8, 6.0); emis52(gold52, fF + 40, 1.2)
kf52(bt52, fF, loc=(PUP.x + 0.45, PUP.y - 0.25, 0.02))
kf52(bt52, fF + 18, loc=(TH["origin"].x - 0.3, TH["origin"].y - 0.4, 1.9), sc=1.8)
kf52(bt52, fF + 18, rot=(0, 0, 0)); kf52(bt52, fF + 60, rot=(0, 0, math.radians(360)))
jingle52(bt52, fF + 60, F(ST["t1"]) - 6, 18)
kf52(bt52, F(ST["t1"]) - 2, sc=1.8); kf52(bt52, F(ST["t1"]), sc=0.0)
vfx.emitter("s52_found", (TH["origin"].x - 0.3, TH["origin"].y - 0.4, 1.9), pc52, 500, fF + 16, fF + 26, 50, (1.0, 0.85, 0.3), size=0.03, vel_rand=1.4, gravity=0.3, strength=1.8, radius=0.2)
pt = TH.get("tail")
if pt is not None:
    ff = F(ST["t0"])
    while ff < F(ST["t1"]):
        kf52(pt, ff, rot=(0, 0, math.radians(25))); kf52(pt, ff + 5, rot=(0, 0, math.radians(-25))); ff += 10

# ---------------- fireside: bell on the post box glows and flies to Santa ----------------
FS = SETS["fireside"]; PX_, PY_ = FS["post"]; SF = sc52["fireside"]
bf52 = bell52("s52_bell_f")
kf52(bf52, 1, loc=(PX_, PY_, 1.27), sc=0.0)
kf52(bf52, F(SF["t0"]) - 1, sc=0.0); kf52(bf52, F(SF["t0"]), sc=1.3)
lj = ln52("jingle jingle", after=SF["t0"]); lg2 = ln52("glows gold", after=SF["t0"]); lu = ln52("flies into the stars", after=SF["t0"])
jingle52(bf52, F(lj["t0"]), F(lg2["t0"]), 28)
emis52(gold52, F(lg2["t0"]) - 1, 1.2); emis52(gold52, F(lg2["t0"]) + 10, 9.0)
kf52(bf52, F(lg2["t0"]) + 10, loc=(PX_, PY_, 1.27))
kf52(bf52, F(lu["t1"]), loc=(PX_ - 1.6, PY_ + 1.5, 4.2), sc=0.4); kf52(bf52, F(lu["t1"]) + 2, sc=0.0)
emis52(gold52, F(lu["t1"]) + 4, 1.0)
vfx.emitter("s52_upgo", (PX_, PY_, 1.3), pc52, 900, F(lg2["t0"]) + 8, F(lu["t1"]), 50, (1.0, 0.85, 0.35), size=0.03, vel_obj=(0, 0, 1.2), vel_rand=0.5, gravity=-0.1, strength=1.0, radius=0.25)
fl52 = FS["flag"]; kf52(fl52, F(lj["t0"]), rot=(math.radians(-90), 0, 0)); kf52(fl52, F(lj["t0"]) + 6, rot=(0, 0, 0))
# finale song: gold + red confetti on every chorus, sparkles at the very end
for l in [l for l in _L52 if l.get("sect", "").startswith("s3:Chorus")][::2]:
    vfx.emitter(f"s52_conf{int(l['t0'])}", (FS["origin"].x, FS["origin"].y - 0.8, 3.2), pc52, 500, F(l["t0"]), F(l["t0"]) + 12, 90,
                (1.0, 0.8, 0.25) if int(l["t0"]) % 2 else (0.95, 0.25, 0.2), size=0.035, vel_rand=1.6, gravity=0.35, strength=1.6, radius=1.2)
lm = [l for l in _L52 if l.get("sect", "").startswith("s3:Outro")]
if lm:
    vfx.emitter("s52_final", (FS["origin"].x, FS["origin"].y - 0.8, 3.0), pc52, 1200, F(lm[-1]["t0"]), F(lm[-1]["t1"]) + 30, 120, (1.0, 0.9, 0.5), size=0.035, vel_rand=2.0, gravity=0.3, strength=2.0, radius=1.5)
