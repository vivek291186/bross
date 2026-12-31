# Song 29 (The Big Race, sports day): a starter's puff of smoke and a whistle burst on "GO!", the crowd's flags wave, dust puffs
# when Buddy trips (verse 2), sparkles when Vihaan helps him up, the finish ribbon snaps in two on "Hands up high at the finish
# line", confetti on the final chorus, and a gold medal appears on every kid on "Gold medals for everyone!".
import json
_LN = json.load(open("/mnt/user-data/outputs/song29/lines.json"))["lines"]
S = SETS["sports"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def sect(n): return [l for l in _LN if l["sect"] == n]
in29 = sect("Intro"); v1_29 = sect("Verse"); ch29 = sect("Chorus"); v2_29 = sect("Verse2"); br29 = sect("Bridge"); out29 = sect("Outro")
SX, FX = O.x + S["start_x"], O.x + S["finish_x"]
# hurdles off the track (this is a running race)
for h in S["hurdles"]: key_vis(h, 1, False)
# GO! (end of the intro line): starter's smoke puff + whistle burst
fgo = F(in29[0]["t1"]) - 8 if in29 else F(10.5)
vfx.emitter("go29_smoke", (SX - 0.6, O.y - 0.4, 1.7), pc, 260, fgo, fgo + 6, 40, (0.95, 0.95, 0.95), size=0.05, vel_obj=(0, 0, 0.8), vel_rand=0.9, gravity=-0.05, strength=1.0, radius=0.15)
vfx.flash("go29_flash", (SX - 0.6, O.y - 0.4, 1.7), pc, fgo, 600, (1.0, 0.85, 0.5), dur=6)
vfx.emitter("go29_burst", (O.x, O.y - 1.2, 1.6), pc, 300, fgo, fgo + 5, 30, (1.0, 0.9, 0.4), size=0.02, vel_rand=2.2, gravity=0.0, strength=8.0, radius=0.4)
# "ready, steady, go!" at the end of verse 1: another burst over the kids
if len(v1_29) >= 4:
    f4 = F(v1_29[3]["t1"]) - 10
    vfx.emitter("go29_b2", (O.x, O.y - 1.2, 1.9), pc, 300, f4, f4 + 5, 30, (1.0, 0.5, 0.4), size=0.02, vel_rand=2.2, gravity=0.0, strength=8.0, radius=0.4)
# Buddy trips (verse 2 line 1): dust puff + dizzy stars; Vihaan helps (line 3): sparkles between them
BX, BY = O.x + 1.6, O.y - 1.0
if v2_29:
    ft = F(v2_29[0]["t0"]) + 18
    vfx.emitter("trip29_dust", (BX, BY, 0.08), pc, 220, ft, ft + 8, 34, (0.85, 0.6, 0.45), size=0.03, vel_obj=(0, 0, 0.6), vel_rand=1.0, gravity=0.3, strength=0.4, radius=0.25)
    vfx.emitter("trip29_stars", (BX, BY, 1.25), pc, 60, ft + 4, ft + 40, 30, (1.0, 0.9, 0.3), size=0.02, vel_rand=0.6, gravity=-0.1, strength=10.0, radius=0.2)
if len(v2_29) >= 3:
    fh = F(v2_29[2]["t0"])
    vfx.emitter("help29", (BX - 0.2, BY - 0.1, 0.9), pc, 200, fh, fh + 30, 34, (1.0, 0.75, 0.85), size=0.015, vel_rand=0.8, gravity=-0.05, strength=8.0, radius=0.25)
# finish ribbon snaps on final chorus line 3 ("Hands up high at the finish line")
RIB = S["ribbon"]
fc = ch29[4:] if len(ch29) > 4 else ch29[-2:]
frib = F(fc[2]["t0"]) if len(fc) > 2 else F(fc[-1]["t0"])
key_vis(RIB, frib, False)
rm = sets2.M("rib29_m", (1.0, 0.2, 0.25), 0.5)
W29 = 4 * S["lane_w"] + 0.3; RY = O.y + S["lane_y0"] + 2 * S["lane_w"]
for s_ in (-1, 1):
    half = sets2.box(f"rib29_{s_}", (0.02, W29 / 2, 0.05), (FX, RY + s_ * W29 / 4, 0.9), rm, pc, 0)
    key_vis(half, 1, False); key_vis(half, frib, True)
    half.keyframe_insert("location", frame=frib); half.keyframe_insert("rotation_euler", frame=frib)
    half.location = (FX + 0.3, RY + s_ * (W29 / 2 + 0.05), 0.35); half.rotation_euler = (s_ * 1.2, 0, 0)
    half.keyframe_insert("location", frame=frib + 14); half.keyframe_insert("rotation_euler", frame=frib + 14)
vfx.emitter("rib29_burst", (FX, RY, 0.9), pc, 300, frib, frib + 6, 30, (1.0, 0.85, 0.3), size=0.02, vel_rand=2.0, gravity=0.2, strength=8.0, radius=0.3)
# confetti: final chorus + outro
for j, l in enumerate(fc[:1] + out29[:1]):
    f0 = F(l["t0"])
    vfx.emitter(f"conf29_{j}", (O.x, O.y + 0.3, 3.6), pc, 800, f0, f0 + 90, 70, (1.0, 0.5, 0.3), size=0.03, vel_rand=1.5, gravity=0.4, strength=4.0, radius=3.2)
# gold medals for everyone (outro)
fmd = F(out29[0]["t0"]) if out29 else F(_LN[-1]["t0"])
gold = sets2.M("medal29_gold", (1.0, 0.78, 0.2), 0.2, metal=1.0, emit=(1, 0.7, 0.2), emit_str=0.5)
ribm = sets2.M("medal29_rib", (0.15, 0.35, 0.95), 0.5)
for k in ["vanu", "aarav", "vihaan", "himank", "buddy"]:
    arm = CH[k]["arm"]; sb = [b for b in arm.data.bones if b.name.endswith(":Spine2")][0]
    md = bpy.data.objects.new(f"medal29_{k}", None); pc.objects.link(md)
    sets2.cyl(f"medal29_disc_{k}", 0.05 if k != "buddy" else 0.075, 0.01, (0, -0.14, -0.08), gold, pc, 20, rot=(math.radians(90), 0, 0)).parent = md
    sets2.box(f"medal29_rib_{k}", (0.03, 0.01, 0.14), (0, -0.13, 0.0), ribm, pc, 0).parent = md
    md.parent = arm; md.parent_type = "BONE"; md.parent_bone = sb.name; md.rotation_euler = (math.radians(-90), 0, 0)
    key_vis(md, 1, False); key_vis(md, fmd, True)
    vfx.emitter(f"medal29_sp_{k}", (O.x + {"vanu": 0, "aarav": -0.8, "vihaan": 0.8, "himank": -1.6, "buddy": 1.6}[k], O.y + {"vanu": -1.7, "aarav": -1.5, "vihaan": -1.5, "himank": -1.0, "buddy": -1.0}[k], 1.0), pc, 60, fmd, fmd + 6, 24, (1.0, 0.85, 0.3), size=0.015, vel_rand=1.4, gravity=0.0, strength=10.0, radius=0.1)
print("props_song29 ok; go", fgo, "rib", frib, "medals", fmd)
