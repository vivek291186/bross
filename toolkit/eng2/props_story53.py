# Story 53: THE BUS LOST ITS WHEEL! (busroad -> barnyard -> garage -> busroad).
# Road: the bus's front wheel pops off (BOINK) with a little bus wobble and rolls away down the road; on the chase song the wheel
# keeps rolling across the road. Farm: animal heads nod on their sounds; the wheel peeks out from behind the haystack and rolls
# to the middle when it is found. Garage: the bus waits without its wheel; tools tap and twist on the song, the loose wheel slides
# onto the hub on "the wheel is fixed" with a sparkle burst. Road again: the wheel is back, a cow has come to say bye, the bus
# bounces with its engine running, wheels spin, and it drives off at the very end.
import json
_L53 = json.load(open("/mnt/user-data/outputs/story53/lines.json"))["lines"]
_T53 = json.load(open("/mnt/user-data/outputs/story53/timeline.json"))
pc53 = sets2.col("props")
def ln53(sub, after=0.0):
    for x53 in _L53:
        if sub.lower() in x53["text"].lower() and x53["t0"] >= after: return x53
    raise KeyError(sub)
def kf53(o, fr53, loc=None, sc=None, rot=None):
    if loc is not None: o.location = loc; o.keyframe_insert("location", frame=max(1, fr53))
    if sc is not None: o.scale = (sc, sc, sc); o.keyframe_insert("scale", frame=max(1, fr53))
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=max(1, fr53))
def lin53(o):
    if o.animation_data and o.animation_data.action:
        for fc53 in o.animation_data.action.fcurves:
            for kp53 in fc53.keyframe_points: kp53.interpolation = "LINEAR"
scs53 = _T53["scenes"]
segT53 = {s53["k"]: s53 for s53 in _T53["segs"]}
blk53 = sets2.M("s53_tyre", (0.08, 0.08, 0.09), 0.6); hub53 = sets2.M("s53_hub", (0.85, 0.85, 0.88), 0.2, metal=0.9)
def wheel53(name, loc):
    g53 = bpy.data.objects.new(name, None); pc53.objects.link(g53); g53.location = loc
    sets2.cyl(name + "_t", 0.42, 0.28, (0, 0, 0), blk53, pc53, 28, rot=(math.radians(90), 0, 0)).parent = g53
    sets2.cyl(name + "_h", 0.2, 0.3, (0, 0, 0), hub53, pc53, 16, rot=(math.radians(90), 0, 0)).parent = g53
    return g53
def roll53(o, f0, f1, x0, x1, y, z=0.42, spins=None):
    d53 = x1 - x0; ang53 = d53 / 0.42
    kf53(o, f0, loc=(x0, y, z), rot=(0, 0, 0)); kf53(o, f1, loc=(x1, y, z), rot=(0, ang53, 0)); lin53(o)

# ---------------- road, scene 1 ----------------
BR53 = SETS["busroad"]; OB53 = BR53["origin"]; bus53 = BR53["bus"]; W53 = BR53["wheels"]; RY53 = BR53["ry"]
sc1_53 = [s53 for s53 in scs53 if s53["set"] == "busroad"][0]; sc4_53 = [s53 for s53 in scs53 if s53["set"] == "busroad"][-1]
lb53 = ln53("BOINK"); fb53 = F(lb53["t0"]) + 4
fw0_53 = W53[0]; home53 = tuple(fw0_53.location)
kf53(fw0_53, 1, loc=home53, rot=(0, 0, 0))
kf53(fw0_53, fb53, loc=home53, rot=(0, 0, 0))
kf53(fw0_53, fb53 + 6, loc=(home53[0] - 0.15, home53[1] - 0.5, home53[2] + 0.35), rot=(0, 0, math.radians(10)))
kf53(fw0_53, fb53 + 12, loc=(home53[0] + 0.1, home53[1] - 0.6, home53[2]), rot=(0, math.radians(30), 0))
lr53 = ln53("Roll, roll, roll", after=lb53["t0"]); fr1_53 = F(lr53["t1"]) + 10
kf53(fw0_53, fr1_53, loc=(home53[0] + 9.5, home53[1] - 0.6, home53[2]), rot=(0, (9.4) / 0.42, 0))
for fc in fw0_53.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        if kp.co[0] >= fb53 + 12: kp.interpolation = "LINEAR"
# bus wobble when the wheel pops
kf53(bus53, 1, loc=tuple(bus53.location), rot=(0, 0, 0))
kf53(bus53, fb53, rot=(0, 0, 0)); kf53(bus53, fb53 + 5, rot=(math.radians(-3), math.radians(-2.5), 0)); kf53(bus53, fb53 + 9, rot=(math.radians(-1.5), math.radians(-1.8), 0))
vfx.emitter("s53_boink", (OB53.x + home53[0] - 0.6, RY53 - 0.9, 0.5), pc53, 120, fb53, fb53 + 4, 22, (1, 0.9, 0.4), size=0.03, vel_rand=1.4, gravity=0.6, strength=1.5, radius=0.1)
# chase song: a second wheel object rolls across the road on every chorus line (the real wheel stays gone)
cw53 = wheel53("s53_chasewheel", (OB53.x - 8, RY53 - 0.6, 0.42)); kf53(cw53, 1, sc=0.0)
for x53 in [x for x in _L53 if x.get("sect", "").startswith("s1:Chorus") or x.get("sect", "").startswith("s1:Verse")]:
    f0_ = F(x53["t0"]) - 4; f1_ = F(x53["t1"]) + 8
    kf53(cw53, f0_ - 1, sc=0.0); kf53(cw53, f0_, sc=1.0)
    roll53(cw53, f0_, f1_, OB53.x - 6.5, OB53.x + 6.5, RY53 - 0.6)
    kf53(cw53, f1_, sc=1.0); kf53(cw53, f1_ + 1, sc=0.0)
# ---------------- farm ----------------
BY53 = SETS["barnyard"]; OY53 = BY53["origin"]; HX53, HY53 = BY53["hay"]; sc2_53 = [s53 for s53 in scs53 if s53["set"] == "barnyard"][0]
fwh53 = wheel53("s53_farmwheel", (HX53 + 0.75, HY53 + 0.55, 0.42)); kf53(fwh53, 1, sc=0.0)
kf53(fwh53, F(sc2_53["t0"]) - 1, sc=0.0); kf53(fwh53, F(sc2_53["t0"]), sc=1.0, loc=(HX53 + 0.75, HY53 + 0.55, 0.42), rot=(0, 0, 0))
lh53 = ln53("behind the haystack", after=sc2_53["t0"]); fh53 = F(lh53["t0"])
kf53(fwh53, fh53, loc=(HX53 + 0.75, HY53 + 0.55, 0.42), rot=(0, 0, 0))
kf53(fwh53, fh53 + 10, loc=(HX53 + 1.0, HY53 + 0.2, 0.55), rot=(0, 0.6, 0))
kf53(fwh53, fh53 + 40, loc=(OY53.x - 1.2, OY53.y + 0.6, 0.42), rot=(0, 4.0, 0))
kf53(fwh53, F(sc2_53["t1"]) - 1, sc=1.0); kf53(fwh53, F(sc2_53["t1"]), sc=0.0)
vfx.emitter("s53_found", (OY53.x - 1.2, OY53.y + 0.6, 1.0), pc53, 300, fh53 + 38, fh53 + 46, 40, (1.0, 0.9, 0.4), size=0.03, vel_rand=1.3, gravity=0.3, strength=1.6, radius=0.2)
def nod53(head, f0, f1, amp=14, step=8):
    ff53 = f0
    while ff53 < f1:
        kf53(head, ff53, rot=(math.radians(amp), 0, 0)); kf53(head, ff53 + step // 2, rot=(math.radians(-amp * 0.4), 0, 0)); ff53 += step
    kf53(head, f1 + 2, rot=(0, 0, 0))
AN53 = BY53["animals"]
for nm53, (body53, head53) in AN53.items(): kf53(head53, 1, rot=(0, 0, 0))
for word53, nm53 in (("moo", "cow"), ("baa", "sheep"), ("oink", "pig"), ("quack", "duck")):
    for x53 in _L53:
        if x53["t0"] >= sc2_53["t0"] and x53["t0"] < sc2_53["t1"] and word53 in x53["text"].lower():
            nod53(AN53[nm53][1], F(x53["t0"]), F(x53["t1"]), 16 if nm53 != "duck" else 22)
# duck waddle all through the farm scene
dk53 = AN53["duck"][0]; dx53 = dk53.location.copy(); ff = F(sc2_53["t0"])
while ff < F(sc2_53["t1"]):
    kf53(dk53, ff, rot=(0, math.radians(8), 0)); kf53(dk53, ff + 6, rot=(0, math.radians(-8), 0)); ff += 12
# ---------------- garage ----------------
GR53 = SETS["garage"]; OG53 = GR53["origin"]; GW53 = GR53["wheels"]; sc3_53 = [s53 for s53 in scs53 if s53["set"] == "garage"][0]
gfix53 = ln53("Now the wheel is fixed", after=sc3_53["t0"]); fx53 = F(gfix53["t0"])
kf53(GW53[0], 1, sc=0.0); kf53(GW53[0], fx53 + 17, sc=0.0); kf53(GW53[0], fx53 + 18, sc=1.0)
gb53 = GR53["bus"]; slot53 = (gb53.location.x + GW53[0].location.x, gb53.location.y + GW53[0].location.y, 0.42)
lw53 = wheel53("s53_garagewheel", (OG53.x - 2.6, OG53.y + 0.9, 0.42)); kf53(lw53, 1, sc=0.0)
kf53(lw53, F(sc3_53["t0"]) - 1, sc=0.0); kf53(lw53, F(sc3_53["t0"]), sc=1.0, loc=(OG53.x - 2.6, OG53.y + 0.9, 0.42), rot=(0, 0, math.radians(15)))
kf53(lw53, fx53, loc=(OG53.x - 2.6, OG53.y + 0.9, 0.42), rot=(0, 0, math.radians(15)))
kf53(lw53, fx53 + 16, loc=slot53, rot=(0, 2.0, 0)); kf53(lw53, fx53 + 17, sc=1.0); kf53(lw53, fx53 + 18, sc=0.0)
vfx.emitter("s53_fixed", (slot53[0], slot53[1] - 0.5, 0.6), pc53, 400, fx53 + 16, fx53 + 26, 45, (1.0, 0.85, 0.3), size=0.03, vel_rand=1.4, gravity=0.3, strength=1.8, radius=0.2)
hm53 = GR53["tools"]["hammer"]; wr53 = GR53["tools"]["wrench"]
kf53(hm53, 1, rot=(0, 0, 0)); kf53(wr53, 1, rot=(0, 0, 0))
for x53 in _L53:
    if not (sc3_53["t0"] <= x53["t0"] < sc3_53["t1"]): continue
    t53 = x53["text"].lower()
    if "tap" in t53 or "hammer" in t53:
        ff = F(x53["t0"])
        for _ in range(3): kf53(hm53, ff, rot=(0, math.radians(-25), 0)); kf53(hm53, ff + 4, rot=(0, math.radians(15), 0)); ff += 8
        kf53(hm53, ff + 2, rot=(0, 0, 0))
    if "twist" in t53 or "wrench" in t53:
        ff = F(x53["t0"])
        for _ in range(3): kf53(wr53, ff, rot=(0, math.radians(30), 0)); kf53(wr53, ff + 5, rot=(0, math.radians(-30), 0)); ff += 10
        kf53(wr53, ff + 2, rot=(0, 0, 0))
# ---------------- road, scene 4 ----------------
f4_53 = F(sc4_53["t0"])
kf53(fw0_53, f4_53 - 1, loc=(home53[0] + 9.5, home53[1] - 0.6, home53[2])); kf53(fw0_53, f4_53, loc=home53, rot=(0, 0, 0))
kf53(bus53, f4_53 - 1, rot=(math.radians(-1.5), math.radians(-1.8), 0)); kf53(bus53, f4_53, rot=(0, 0, 0))
# cow came to wave goodbye (copy of the barnyard cow placed by the road)
cow53 = AN53["cow"][0]
cc53 = {}
def dup53(o, parent=None):
    n53 = o.copy()
    if o.data is not None: n53.data = o.data
    pc53.objects.link(n53); n53.parent = parent; cc53[o.name] = n53
    for ch53 in o.children: dup53(ch53, n53)
    return n53
cow2_53 = dup53(cow53)
if cow2_53.animation_data: cow2_53.animation_data_clear()
for ob53 in cc53.values():
    if ob53.animation_data: ob53.animation_data_clear()
cow2_53.location = (OB53.x + 2.6, OB53.y + 0.9, 0); cow2_53.rotation_euler = (0, 0, math.radians(-15))
kf53(cow2_53, 1, sc=0.0); kf53(cow2_53, f4_53 - 1, sc=0.0); kf53(cow2_53, f4_53, sc=1.0)
h2_53 = cc53[AN53["cow"][1].name]
lc53 = ln53("cow came", after=sc4_53["t0"]); nod53(h2_53, F(lc53["t0"]), F(lc53["t1"]) + 20, 18)
# engine running: bus bounce + spinning wheels during the last song, drive off on the outro
s4_53 = segT53["s4"]; fs4 = F(s4_53["T"]); fe4 = F(s4_53["T"] + s4_53["dur"])
z0_53 = bus53.location.z; ff = fs4
while ff < fe4 - 60:
    kf53(bus53, ff, loc=(bus53.location.x, bus53.location.y, z0_53)); kf53(bus53, ff + 3, loc=(bus53.location.x, bus53.location.y, z0_53 + 0.03)); ff += 6
bx53 = bus53.location.x
kf53(bus53, fe4 - 60, loc=(bx53, bus53.location.y, z0_53)); kf53(bus53, fe4 + 30, loc=(bx53 + 9.0, bus53.location.y, z0_53))
for w53 in W53:
    kf53(w53, fs4, rot=(0, 0, 0)); kf53(w53, fe4 + 30, rot=(0, (fe4 + 30 - fs4) * 0.35, 0)); lin53(w53)
lo53 = [x for x in _L53 if x.get("sect", "").startswith("s4:Outro")]
if lo53:
    vfx.emitter("s53_final", (OB53.x, OB53.y - 0.6, 3.0), pc53, 1100, F(lo53[-1]["t0"]), F(lo53[-1]["t1"]) + 30, 110, (1.0, 0.85, 0.3), size=0.035, vel_rand=2.0, gravity=0.35, strength=2.0, radius=1.6)
for x53 in [x for x in _L53 if x.get("sect", "").startswith("s4:Chorus")][::2]:
    vfx.emitter(f"s53_conf{int(x53['t0'])}", (OB53.x, OB53.y - 0.8, 3.2), pc53, 450, F(x53["t0"]), F(x53["t0"]) + 12, 90,
                (1.0, 0.75, 0.1) if int(x53["t0"]) % 2 else (0.2, 0.6, 1.0), size=0.035, vel_rand=1.6, gravity=0.35, strength=1.6, radius=1.2)
