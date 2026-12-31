# Story 4 (गोलू हाथी की छींक, Didi story, zoo): a peacock feather floats into Golu the elephant's trunk, the trunk wiggles and
# lifts "aa... aa..." then AACHOO: a gust bursts out, the monkeys' bananas fly, the giraffe's hat flies off and a penguin slips into
# the pool (chhapaak). Golu droops sadly; Vihaan pulls the feather out (sparkles); Golu bows "sorry" (hearts), dips his trunk in
# the pool and showers everyone with a cool spray (phurr); monkeys dance and penguins bounce.
import json
_TL4 = json.load(open("/mnt/user-data/outputs/story4/timeline.json"))
OFF4 = _TL4.get("off", 0.0)
def T(t): return F(t + OFF4)
S = SETS["zoo"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
END4 = F(_TL4["total"]) + 2
ELE = S["elephant"]; TR = S["trunk"]; GIR = S["giraffe"]; MONK = S["monkeys"]; PENG = S["penguins"]
bpy.context.view_layer.update()
def tip_world():
    segs = sorted([o for o in TR.children if o.name.startswith(ELE.name + "_tr")], key=lambda o: o.name)
    return (segs[-1].matrix_world @ Vector((0, 0, -0.08))).copy() if segs else (TR.matrix_world.translation.copy())
TIP0 = tip_world()
# Golu is a little elephant: make him a bit smaller
ELE.scale = (0.8, 0.8, 0.8); ELE.keyframe_insert("scale", frame=1)
bpy.context.view_layer.update(); TIP0 = tip_world()
# ---------------- the feather ----------------
FE = bpy.data.objects.new("fea4", None); pc.objects.link(FE)
sets2.cyl("fea4_stem", 0.006, 0.45, (0, 0, 0.0), sets2.M("fea4_stem", (0.85, 0.85, 0.7), 0.5), pc, 6).parent = FE
sets2.sph("fea4_vane", 0.07, (0, 0, 0.12), sets2.M("fea4_vane", (0.1, 0.55, 0.45), 0.4, emit=(0.05, 0.3, 0.25), emit_str=0.5), pc, seg=12, scale=(0.6, 0.15, 1.8)).parent = FE
sets2.sph("fea4_eye", 0.03, (0, -0.012, 0.17), sets2.M("fea4_eye", (0.1, 0.25, 0.85), 0.3, emit=(0.1, 0.3, 0.9), emit_str=1.0), pc, seg=10, scale=(1, 0.3, 1.2)).parent = FE
sets2.sph("fea4_eye2", 0.015, (0, -0.016, 0.17), sets2.M("fea4_eye2", (0.05, 0.05, 0.1), 0.3), pc, seg=8, scale=(1, 0.3, 1.2)).parent = FE
ff0, ff1 = T(9.8), T(13.6)
START = TIP0 + Vector((-0.9, -0.6, 1.4))
key_vis(FE, 1, False); key_vis(FE, ff0, True)
for f in range(ff0, ff1 + 1, 2):
    u = ease((f - ff0) / (ff1 - ff0)); p = START.lerp(TIP0 + Vector((0, 0, 0.1)), u) + Vector((0.15 * math.sin(f * 0.25) * (1 - u), 0, 0))
    FE.location = p; FE.rotation_euler = (0.4 * math.sin(f * 0.2) * (1 - u), 0.6 * math.cos(f * 0.17) * (1 - u) + 3.0 * u, 0)
    FE.keyframe_insert("location", frame=f); FE.keyframe_insert("rotation_euler", frame=f)
# ---------------- trunk: tickle wiggle, lift, sneeze ----------------
def trunk(f, rx, rz=0.0):
    TR.rotation_euler = (rx, 0, rz); TR.keyframe_insert("rotation_euler", frame=f)
trunk(1, 0.0)
for f in range(T(14.9), T(16.3), 3): trunk(f, 0.15 * math.sin(f * 1.3), 0.12 * math.cos(f * 1.1))
trunk(T(16.4), 0.0); trunk(T(17.6), -1.1)         # lifts: aa... aa...
fsn = T(17.85)
trunk(fsn, -1.1); trunk(fsn + 4, 0.55); trunk(fsn + 10, 0.2); trunk(fsn + 20, 0.0)
ELE.rotation_euler = (0, 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=fsn)
ELE.rotation_euler = (math.radians(8), 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=fsn + 4)
ELE.rotation_euler = (0, 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=fsn + 14)
gust = vfx.emitter("sneeze4", tuple(TIP0), pc, 900, fsn + 2, fsn + 12, 26, (0.85, 0.95, 1.0), size=0.025, vel_obj=(-1.0, -6.0, 0.8), vel_rand=1.6, gravity=0.0, strength=1.4, radius=0.15)
vfx.emitter("sneeze4b", tuple(TIP0), pc, 300, fsn + 2, fsn + 8, 20, (1.0, 1.0, 1.0), size=0.05, vel_obj=(-0.5, -3.5, 0.5), vel_rand=1.0, gravity=0.0, strength=0.8, radius=0.1)
# ---------------- bananas fly off the monkey island (22.8) ----------------
MX, MY = S["monk_xy"]
banm = sets2.M("ban4", (1.0, 0.85, 0.15), 0.5)
fb = T(22.9)
for k in range(6):
    bn = bpy.data.objects.new(f"ban4_{k}", None); pc.objects.link(bn)
    sets2.sph(f"ban4_{k}_m", 0.05, (0, 0, 0), banm, pc, seg=10, scale=(2.6, 0.7, 0.7)).parent = bn
    p0 = Vector((MX - 0.3 + 0.12 * k, MY - 0.2, 0.45)); bn.location = p0; bn.keyframe_insert("location", frame=1); bn.keyframe_insert("location", frame=fb)
    p1 = p0 + Vector((1.0 + 0.3 * k, 1.5 + 0.2 * k, 0.0))
    for j in range(1, 13):
        u = j / 12; bn.location = p0.lerp(p1, u) + Vector((0, 0, 2.2 * math.sin(math.pi * u * 0.9))); bn.keyframe_insert("location", frame=fb + j * 2)
        bn.rotation_euler = (j * 0.7, j * 0.4, 0); bn.keyframe_insert("rotation_euler", frame=fb + j * 2)
    key_vis(bn, fb + 30, False)
for i, mk in enumerate(MONK):
    base = mk.location.copy(); mk.keyframe_insert("location", frame=1)
    for f in (fb, fb + 6, fb + 12, fb + 18):
        mk.location = base + Vector((0, 0, 0.25 if (f - fb) % 12 == 6 else 0)); mk.keyframe_insert("location", frame=f)
    fd = T(69.2) + i * 4                                   # monkeys dance at the end
    for j in range(0, T(72.6) - fd, 6):
        mk.location = base + Vector((0, 0, 0.22 if j % 12 == 6 else 0)); mk.rotation_euler = (0, 0, 0.5 * math.sin(j * 0.3)); mk.keyframe_insert("location", frame=fd + j); mk.keyframe_insert("rotation_euler", frame=fd + j)
    mk.location = base; mk.rotation_euler = (0, 0, 0); mk.keyframe_insert("location", frame=T(73.0)); mk.keyframe_insert("rotation_euler", frame=T(73.0))
# ---------------- the giraffe's hat flies off (25.0) ----------------
gh = GIR.matrix_world @ Vector((0, -0.8, 3.27))
HAT = bpy.data.objects.new("hat4", None); pc.objects.link(HAT); HAT.location = gh
hm = sets2.M("hat4_m", (0.95, 0.2, 0.25), 0.5)
sets2.cyl("hat4_crown", 0.1, 0.16, (0, 0, 0.08), hm, pc, 16).parent = HAT
sets2.cyl("hat4_brim", 0.18, 0.02, (0, 0, 0.0), hm, pc, 20).parent = HAT
sets2.cyl("hat4_band", 0.102, 0.035, (0, 0, 0.03), sets2.M("hat4_band", (1, 0.85, 0.2), 0.4), pc, 16).parent = HAT
fh = T(25.2)
HAT.keyframe_insert("location", frame=1); HAT.keyframe_insert("location", frame=fh); HAT.keyframe_insert("rotation_euler", frame=fh)
for j in range(1, 16):
    u = j / 15; HAT.location = gh + Vector((-1.4 * u, -1.0 * u, 0.9 * math.sin(math.pi * u) - 3.0 * u * u)); HAT.rotation_euler = (j * 0.5, j * 0.3, j * 0.2)
    HAT.keyframe_insert("location", frame=fh + j * 2); HAT.keyframe_insert("rotation_euler", frame=fh + j * 2)
# ---------------- a penguin slips into the pool (27.3 - 30.9) ----------------
PX, PY = S["peng_xy"]
PG = PENG[-1]; pb = PG.location.copy()
fp0, fsp = T(27.6), T(29.95)
PG.keyframe_insert("location", frame=1); PG.keyframe_insert("rotation_euler", frame=1); PG.keyframe_insert("location", frame=fp0); PG.keyframe_insert("rotation_euler", frame=fp0)
for j in range(1, 13):
    u = j / 12; PG.location = pb.lerp(Vector((PX + 0.3, PY + 0.1, 0.32)), u) + Vector((0, 0, 0.35 * math.sin(math.pi * u) + 0.3 * u)); PG.rotation_euler = (-1.3 * u, 0, 0.4 * u)
    PG.keyframe_insert("location", frame=fp0 + int((fsp - fp0) * u)); PG.keyframe_insert("rotation_euler", frame=fp0 + int((fsp - fp0) * u))
PG.location = (PX + 0.3, PY + 0.1, 0.05); PG.keyframe_insert("location", frame=fsp + 8)
PG.location = (PX + 0.3, PY + 0.1, 0.2); PG.rotation_euler = (0, 0, 0.4); PG.keyframe_insert("location", frame=fsp + 30); PG.keyframe_insert("rotation_euler", frame=fsp + 30)
vfx.emitter("splash4", (PX + 0.3, PY + 0.1, 0.4), pc, 500, fsp, fsp + 6, 30, (0.6, 0.85, 1.0), size=0.025, vel_obj=(0, 0, 2.8), vel_rand=1.4, gravity=1.0, strength=1.5, radius=0.25)
for i, pg in enumerate(PENG[:-1]):                     # penguins bounce/clap at the end
    b0 = pg.location.copy(); pg.keyframe_insert("location", frame=1)
    for j in range(0, T(73.0) - T(69.3), 5):
        pg.location = b0 + Vector((0, 0, 0.12 if j % 10 == 5 else 0)); pg.keyframe_insert("location", frame=T(69.3) + i * 3 + j)
    pg.location = b0; pg.keyframe_insert("location", frame=T(73.4))
# ---------------- Golu is sad (37.0) then the feather comes out (48.6 - 52.2) ----------------
fs0 = T(36.9)
trunk(fs0, 0.0); trunk(fs0 + 12, 0.35); trunk(T(48.4), 0.35)
ELE.keyframe_insert("rotation_euler", frame=fs0)
ELE.rotation_euler = (math.radians(6), 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=fs0 + 12); ELE.keyframe_insert("rotation_euler", frame=T(51.0))
ELE.rotation_euler = (0, 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=T(51.6))
fpull = T(49.3); fout = T(51.1)
FE.keyframe_insert("location", frame=fpull); FE.keyframe_insert("rotation_euler", frame=fpull)
FE.location = TIP0 + Vector((-0.1, -0.15, 0.05)); FE.keyframe_insert("location", frame=fout - 6)
FE.location = TIP0 + Vector((-0.5, -0.6, 0.7)); FE.rotation_euler = (0, 0.4, 0); FE.keyframe_insert("location", frame=fout + 10); FE.keyframe_insert("rotation_euler", frame=fout + 10)
key_vis(FE, T(56.0), False)
vfx.emitter("pull4", tuple(TIP0), pc, 300, fout, fout + 6, 30, (1.0, 0.9, 0.4), size=0.02, vel_rand=1.8, gravity=0.0, strength=10.0, radius=0.15)
trunk(fout, 0.35); trunk(fout + 8, -0.4); trunk(fout + 20, 0.0)
# ---------------- "sorry!" bow + hearts (53.4) ----------------
fso = T(55.0)
ELE.keyframe_insert("rotation_euler", frame=fso)
ELE.rotation_euler = (math.radians(14), 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=fso + 10); ELE.keyframe_insert("rotation_euler", frame=fso + 30)
ELE.rotation_euler = (0, 0, math.radians(15)); ELE.keyframe_insert("rotation_euler", frame=fso + 44)
vfx.emitter("heart4", tuple(TIP0 + Vector((0, 0, 0.9))), pc, 120, fso, fso + 30, 40, (1.0, 0.4, 0.6), size=0.04, vel_obj=(0, 0, 0.6), vel_rand=0.6, gravity=-0.1, strength=6.0, radius=0.3)
# ---------------- fills the trunk and sprays everyone (57.4 - 64.7) ----------------
ffill, fspr = T(57.6), T(59.85)
trunk(ffill, 0.0); trunk(ffill + 14, 0.9); trunk(fspr - 10, 0.9); trunk(fspr - 2, -1.2); trunk(T(64.8), -1.2); trunk(T(65.6), 0.0)
bpy.context.view_layer.update()
up_tip = TIP0 + Vector((0, 0.2, 0.9))
vfx.emitter("spray4", tuple(up_tip), pc, 3000, fspr, T(64.6), 34, (0.65, 0.88, 1.0), size=0.018, vel_obj=(-0.6, -3.2, 3.6), vel_rand=1.2, gravity=1.0, strength=1.6, radius=0.12)
vfx.emitter("mist4", (O.x + 0.2, O.y - 1.2, 3.4), pc, 2500, fspr + 18, T(65.0), 30, (0.7, 0.9, 1.0), size=0.012, vel_obj=(0, 0, -3.0), vel_rand=0.3, gravity=1.0, strength=1.8, radius=2.6)
# cameras (behind the kids' line, y > O.y-0.8)
S["cams"]["insert:bananas"] = ((O.x + 2.2, O.y - 0.55, 1.4), (MX, MY + 0.2, 1.1), 30)
S["cams"]["insert:pool"] = ((PX + 0.3, PY + 2.3, 1.25), (PX + 0.1, PY - 0.1, 0.3), 30)
print("props_story4 ok; sneeze", fsn, "bananas", fb, "hat", fh, "splash", fsp, "pull", fout, "spray", fspr)
