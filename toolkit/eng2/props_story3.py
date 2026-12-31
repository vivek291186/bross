# Story 3 (रूठा हुआ बादल, Didi story, park): a grey sulking cloud with a pouty face (Gumsum) floats above the park, the sun gets
# hot and the flower bed wilts; the cloud says "hunh!" and turns away; the kids make him laugh, his pout turns into a smile, then a
# big open laugh with a wobble, he goes white and rain falls (chham chham), the flowers stand up and bloom, a rainbow appears and
# sparkles celebrate his new name, Hansmukh.
import json
_TL3 = json.load(open("/mnt/user-data/outputs/story3/timeline.json"))
OFF3 = _TL3.get("off", 0.0)
def T(t): return F(t + OFF3)
S = SETS["park"]; O = S["origin"]; pc = sets2.col("props")
def key_vis(obj, f, v):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=max(1, f)); o.keyframe_insert("hide_viewport", frame=max(1, f))
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
END_S3 = F(_TL3["total"]) + 2
def bsdf(m): return m.node_tree.nodes["Principled BSDF"]
def key_col(m, f, rgb):
    b = bsdf(m); b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Base Color"].keyframe_insert("default_value", frame=f)

# ---------------- Gumsum the cloud ----------------
C0 = Vector((O.x + 0.6, O.y + 3.2, 2.9))
CL = bpy.data.objects.new("gum3", None); pc.objects.link(CL); CL.location = C0
cm = sets2.M("gum3_m", (0.55, 0.6, 0.7), 0.85, emit=(0.15, 0.17, 0.22), emit_str=0.6)
for j, (x, z, r) in enumerate([(-0.75, -0.1, 0.42), (-0.35, 0.18, 0.55), (0.15, 0.25, 0.62), (0.62, 0.05, 0.5), (0.95, -0.12, 0.36), (0.1, -0.2, 0.5), (-0.45, -0.22, 0.4)]):
    sets2.sph(f"gum3_p{j}", r, (x, 0.0, z), cm, pc, seg=20, scale=(1.0, 0.75, 0.9)).parent = CL
white = sets2.M("gum3_white", (1, 1, 1), 0.3); ink = sets2.M("gum3_ink", (0.06, 0.05, 0.08), 0.4)
for s_ in (-1, 1):
    sets2.sph(f"gum3_eye{s_}", 0.12, (0.1 + s_ * 0.24, -0.5, 0.2), white, pc, seg=14, scale=(1, 0.5, 1.15)).parent = CL
    sets2.sph(f"gum3_pup{s_}", 0.055, (0.1 + s_ * 0.24, -0.57, 0.17), ink, pc, seg=10, scale=(1, 0.5, 1.1)).parent = CL
# eyebrows: angled in (cross) while sulking, raised when happy
BROWS = []
for s_ in (-1, 1):
    b = sets2.box(f"gum3_brow{s_}", (0.2, 0.03, 0.035), (0.1 + s_ * 0.24, -0.58, 0.38), ink, pc, 0.01); b.parent = CL; BROWS.append((b, s_))
def brows(f, ang, dz):
    for b, s_ in BROWS:
        b.rotation_euler = (0, s_ * ang, 0); b.location = (0.1 + s_ * 0.24, -0.58, 0.38 + dz)
        b.keyframe_insert("rotation_euler", frame=f); b.keyframe_insert("location", frame=f)
# mouths: pout (small round), smile (arc), laugh (big open mouth + tongue)
POUT = sets2.sph("gum3_pout", 0.07, (0.1, -0.55, -0.08), ink, pc, seg=12, scale=(1.1, 0.5, 0.8)); POUT.parent = CL
SMILE = bpy.data.objects.new("gum3_smile", None); pc.objects.link(SMILE); SMILE.parent = CL; SMILE.location = (0.1, -0.56, -0.05)
for k in range(9):
    a = math.radians(200 + k * 17.5); sets2.sph(f"gum3_sm{k}", 0.025, (0.16 * math.cos(a), 0, 0.12 * math.sin(a) + 0.04), ink, pc, seg=8).parent = SMILE
LAUGH = bpy.data.objects.new("gum3_laugh", None); pc.objects.link(LAUGH); LAUGH.parent = CL; LAUGH.location = (0.1, -0.55, -0.1)
sets2.sph("gum3_lm", 0.15, (0, 0, 0), ink, pc, seg=16, scale=(1.2, 0.45, 0.9)).parent = LAUGH
sets2.sph("gum3_tongue", 0.08, (0, -0.03, -0.07), sets2.M("gum3_tg", (0.95, 0.35, 0.4), 0.5), pc, seg=12, scale=(1.2, 0.5, 0.6)).parent = LAUGH
cheekm = sets2.M("gum3_ck", (1.0, 0.5, 0.55), 0.6, emit=(1, 0.4, 0.45), emit_str=0.4)
CHK = []
for s_ in (-1, 1):
    ck = sets2.sph(f"gum3_ck{s_}", 0.08, (0.1 + s_ * 0.42, -0.5, -0.02), cheekm, pc, seg=10, scale=(1, 0.4, 0.7)); ck.parent = CL; CHK.append(ck)
fsm, flg, fhm = T(63.8), T(65.8), T(83.4)
key_vis(POUT, 1, True); key_vis(POUT, fsm, False)
key_vis(SMILE, 1, False); key_vis(SMILE, fsm, True); key_vis(SMILE, flg, False); key_vis(SMILE, T(70.5), True)
key_vis(LAUGH, 1, False); key_vis(LAUGH, flg, True); key_vis(LAUGH, T(70.5), False)
for ck in CHK: key_vis(ck, 1, False); key_vis(ck, fsm, True)
brows(1, -0.45, -0.02); brows(fsm - 4, -0.45, -0.02); brows(fsm + 4, 0.25, 0.05)
# floats in (9.5 - 12.3), bobs, cheeks puff while sulking (20 - 22.5), turns away on "hunh!" (38.1 - 41), back for the plan
far = C0 + Vector((-6.0, 2.0, 0.6))
CL.location = far; CL.keyframe_insert("location", frame=1); CL.keyframe_insert("location", frame=T(9.4))
for f in range(T(9.4), END_S3, 6):
    u = ease((f - T(9.4)) / (T(12.3) - T(9.4)))
    base = far.lerp(C0, u); CL.location = base + Vector((0, 0, 0.06 * math.sin(f * 0.08))); CL.keyframe_insert("location", frame=f)
def cl_scale(f, sx, sz):
    CL.scale = (sx, 1, sz); CL.keyframe_insert("scale", frame=f)
cl_scale(1, 1, 1); cl_scale(T(20.0), 1, 1); cl_scale(T(20.8), 1.12, 0.94); cl_scale(T(21.6), 1, 1); cl_scale(T(22.2), 1.12, 0.94); cl_scale(T(23.0), 1, 1)
CL.rotation_euler = (0, 0, 0); CL.keyframe_insert("rotation_euler", frame=1); CL.keyframe_insert("rotation_euler", frame=T(38.0))
CL.rotation_euler = (0, 0, math.radians(55)); CL.keyframe_insert("rotation_euler", frame=T(38.6)); CL.keyframe_insert("rotation_euler", frame=T(41.5))
CL.rotation_euler = (0, 0, math.radians(15)); CL.keyframe_insert("rotation_euler", frame=T(48.0))   # peeks back at the kids' antics
CL.rotation_euler = (0, 0, 0); CL.keyframe_insert("rotation_euler", frame=T(56.0))
for f in range(flg, T(69.6), 2):                                   # laughing wobble
    CL.rotation_euler = (0, 0.12 * math.sin(f * 1.1), 0); CL.keyframe_insert("rotation_euler", frame=f)
    k = 1.0 + 0.05 * math.sin(f * 1.7); CL.scale = (k, 1, 2 - k); CL.keyframe_insert("scale", frame=f)
CL.rotation_euler = (0, 0, 0); CL.keyframe_insert("rotation_euler", frame=T(69.8)); cl_scale(T(69.8), 1, 1)
# grey -> white when he laughs
key_col(cm, 1, (0.55, 0.6, 0.7)); key_col(cm, flg, (0.55, 0.6, 0.7)); key_col(cm, flg + 30, (1.0, 1.0, 1.0))
b_ = bsdf(cm); b_.inputs["Emission Color"].default_value = (0.15, 0.17, 0.22, 1); b_.inputs["Emission Color"].keyframe_insert("default_value", frame=flg)
b_.inputs["Emission Color"].default_value = (0.75, 0.78, 0.85, 1); b_.inputs["Emission Color"].keyframe_insert("default_value", frame=flg + 30)
# rain: from the cloud and a wide sheet over the kids (chham chham, 69.8 - 82)
fr0, fr1 = T(69.8), T(82.5)
vfx.emitter("rain3_cloud", tuple(C0 + Vector((0.1, 0, -0.4))), pc, 2500, fr0, fr1, 30, (0.6, 0.8, 1.0), size=0.012, vel_obj=(0, 0, -4.0), vel_rand=0.05, gravity=1.0, strength=2.0, radius=0.9)
vfx.emitter("rain3_wide", (O.x + 0.2, O.y - 0.6, 4.6), pc, 5000, fr0 + 6, fr1, 34, (0.6, 0.8, 1.0), size=0.011, vel_obj=(0, 0, -4.0), vel_rand=0.05, gravity=1.0, strength=2.0, radius=3.6)
# name sparkles (83.4): Hansmukh!
vfx.emitter("name3", tuple(C0), pc, 500, fhm, fhm + 10, 34, (1.0, 0.85, 0.4), size=0.03, vel_rand=2.2, gravity=0.0, strength=10.0, radius=0.8)
vfx.emitter("conf3", (O.x, O.y + 0.3, 3.6), pc, 700, fhm + 4, fhm + 70, 70, (1.0, 0.5, 0.8), size=0.03, vel_rand=1.5, gravity=0.4, strength=4.0, radius=3.0)

# ---------------- the hot sun ----------------
SUNP = Vector((O.x - 3.2, O.y + 6.5, 4.4))
SUN = bpy.data.objects.new("sun3", None); pc.objects.link(SUN); SUN.location = SUNP
sunm = sets2.M("sun3_m", (1.0, 0.75, 0.1), 0.4, emit=(1.0, 0.7, 0.1), emit_str=4.0)
sets2.sph("sun3_ball", 0.6, (0, 0, 0), sunm, pc, seg=24).parent = SUN
for k in range(12):
    a = k / 12 * 2 * math.pi
    sets2.cyl(f"sun3_ray{k}", 0.05, 0.35, (0.85 * math.cos(a), 0, 0.85 * math.sin(a)), sunm, pc, 8, rot=(0, -a + math.pi / 2, 0)).parent = SUN
for s_ in (-1, 1): sets2.sph(f"sun3_eye{s_}", 0.06, (s_ * 0.2, -0.56, 0.12), ink, pc, seg=8, scale=(1, 0.5, 1.2)).parent = SUN
for f in range(1, END_S3, 8):
    SUN.rotation_euler = (0, f * 0.01, 0); SUN.keyframe_insert("rotation_euler", frame=f)
fh0 = T(25.1)
bsdf(sunm).inputs["Emission Strength"].keyframe_insert("default_value", frame=fh0)
bsdf(sunm).inputs["Emission Strength"].default_value = 12.0; bsdf(sunm).inputs["Emission Strength"].keyframe_insert("default_value", frame=fh0 + 20)
bsdf(sunm).inputs["Emission Strength"].keyframe_insert("default_value", frame=T(62.0))
bsdf(sunm).inputs["Emission Strength"].default_value = 3.0; bsdf(sunm).inputs["Emission Strength"].keyframe_insert("default_value", frame=T(69.8))
SUN.scale = (1, 1, 1); SUN.keyframe_insert("scale", frame=fh0); SUN.scale = (1.35, 1.35, 1.35); SUN.keyframe_insert("scale", frame=fh0 + 20)
SUN.keyframe_insert("scale", frame=T(62.0)); SUN.scale = (1, 1, 1); SUN.keyframe_insert("scale", frame=T(69.8))
hot = bpy.data.lights.new("sun3_hot", "AREA"); hot.energy = 0; hot.color = (1.0, 0.6, 0.25); hot.size = 6
ho = bpy.data.objects.new("sun3_hot", hot); pc.objects.link(ho); ho.location = (O.x - 2.0, O.y + 2.0, 6.0)
hot.keyframe_insert("energy", frame=fh0); hot.energy = 900; hot.keyframe_insert("energy", frame=fh0 + 20); hot.keyframe_insert("energy", frame=T(62.0)); hot.energy = 0; hot.keyframe_insert("energy", frame=T(69.8))
vfx.emitter("heat3", (O.x - 0.2, O.y + 1.2, 0.3), pc, 160, fh0 + 10, T(40.0), 40, (1.0, 0.75, 0.4), size=0.01, vel_obj=(0, 0, 0.5), vel_rand=0.3, gravity=-0.05, strength=3.0, radius=1.4)

# ---------------- the flower bed: wilts at 28, blooms at 74.7 ----------------
bedm = sets2.M("bed3_soil", (0.35, 0.22, 0.12), 0.95, bump=0.6, bump_scale=30)
sets2.box("bed3", (3.4, 0.5, 0.12), (O.x, O.y + 1.2, 0.06), bedm, pc, 0.03)
stem = sets2.M("fl3_stem", (0.22, 0.6, 0.18), 0.7); petc = [(1, 0.35, 0.45), (1, 0.8, 0.15), (0.6, 0.4, 1), (1, 0.55, 0.2), (0.3, 0.7, 1), (1, 0.35, 0.7), (1, 0.85, 0.3)]
FL = []; fw0, fb0 = T(28.0), T(74.7)
for i in range(7):
    x = O.x - 1.5 + i * 0.5; g = bpy.data.objects.new(f"fl3_{i}", None); pc.objects.link(g); g.location = (x, O.y + 1.2, 0.12)
    sets2.cyl(f"fl3_{i}_st", 0.014, 0.45, (0, 0, 0.225), stem, pc, 8).parent = g
    for s_ in (-1, 1):
        lf = sets2.sph(f"fl3_{i}_lf{s_}", 0.06, (s_ * 0.06, 0, 0.2), stem, pc, seg=10, scale=(1.5, 0.5, 0.3)); lf.parent = g; lf.rotation_euler = (0, s_ * 0.5, 0)
    pm = sets2.M(f"fl3_pet{i}", petc[i], 0.5)
    head = bpy.data.objects.new(f"fl3_{i}_head", None); pc.objects.link(head); head.parent = g; head.location = (0, 0, 0.47)
    for k in range(6):
        a = k / 6 * 2 * math.pi; sets2.sph(f"fl3_{i}_p{k}", 0.045, (0.055 * math.cos(a), -0.01, 0.055 * math.sin(a)), pm, pc, seg=10, scale=(1, 0.4, 1)).parent = head
    sets2.sph(f"fl3_{i}_c", 0.035, (0, -0.02, 0), sets2.M("fl3_ctr", (0.95, 0.75, 0.1), 0.5), pc, seg=10, scale=(1, 0.5, 1)).parent = head
    # droop + shrink head while wilting, spring up + bigger bloom after the rain
    g.rotation_euler = (0, 0, 0); g.keyframe_insert("rotation_euler", frame=fw0 + i * 2)
    g.rotation_euler = (math.radians(-55), 0, 0); g.keyframe_insert("rotation_euler", frame=fw0 + 30 + i * 2); g.keyframe_insert("rotation_euler", frame=fb0 + i * 3)
    g.rotation_euler = (math.radians(6), 0, 0); g.keyframe_insert("rotation_euler", frame=fb0 + 10 + i * 3)
    g.rotation_euler = (0, 0, 0); g.keyframe_insert("rotation_euler", frame=fb0 + 16 + i * 3)
    head.scale = (1, 1, 1); head.keyframe_insert("scale", frame=fw0); head.scale = (0.6, 0.6, 0.6); head.keyframe_insert("scale", frame=fw0 + 30)
    head.keyframe_insert("scale", frame=fb0 + i * 3); head.scale = (1.7, 1.7, 1.7); head.keyframe_insert("scale", frame=fb0 + 10 + i * 3)
    head.scale = (1.45, 1.45, 1.45); head.keyframe_insert("scale", frame=fb0 + 16 + i * 3)
    key_col(pm, 1, petc[i]); key_col(pm, fw0, petc[i]); key_col(pm, fw0 + 30, tuple(0.45 * c + 0.2 for c in petc[i])); key_col(pm, fb0, tuple(0.45 * c + 0.2 for c in petc[i])); key_col(pm, fb0 + 12, petc[i])
    vfx.emitter(f"bloom3_{i}", (x, O.y + 1.2, 0.6), pc, 40, fb0 + i * 3, fb0 + i * 3 + 4, 20, (1.0, 0.9, 0.5), size=0.01, vel_rand=1.0, gravity=0.0, strength=8.0, radius=0.05)
    FL.append(g)

# ---------------- rainbow (78.7) ----------------
bowcols = [(1, 0.15, 0.15), (1, 0.55, 0.1), (1, 0.95, 0.2), (0.25, 0.85, 0.3), (0.2, 0.55, 1), (0.6, 0.3, 0.95)]
BOW = bpy.data.objects.new("bow3", None); pc.objects.link(BOW); BOW.location = (O.x + 1.0, O.y + 14.0, -1.6)
for k, cc in enumerate(bowcols):
    bpy.ops.mesh.primitive_torus_add(major_radius=6.4 - k * 0.3, minor_radius=0.15, major_segments=96, minor_segments=8, location=(0, 0, 0))
    t_ = bpy.context.active_object; t_.name = f"bow3_{k}"
    for cc_ in list(t_.users_collection): cc_.objects.unlink(t_)
    pc.objects.link(t_); t_.data.materials.append(sets2.M(f"bow3_m{k}", cc, 0.5, emit=cc, emit_str=2.5)); t_.rotation_euler = (math.radians(90), 0, 0); t_.parent = BOW
key_vis(BOW, 1, False); fbw = T(78.7); key_vis(BOW, fbw, True)
BOW.scale = (0.05, 0.05, 0.05); BOW.keyframe_insert("scale", frame=fbw); BOW.scale = (1, 1, 1); BOW.keyframe_insert("scale", frame=fbw + 24)

# ---------------- cameras (behind the kids' line, y > O.y-0.8) ----------------
S["cams"]["insert:cloud"] = ((O.x + 0.4, O.y - 0.5, 1.35), (C0.x + 0.1, C0.y, C0.z + 0.05), 30)
S["cams"]["insert:sun"] = ((O.x - 0.6, O.y - 0.5, 1.3), (SUNP.x, SUNP.y, SUNP.z), 32)
S["cams"]["insert:plants"] = ((O.x + 0.3, O.y - 0.4, 0.75), (O.x, O.y + 1.2, 0.35), 28)
S["cams"]["insert:rainbow"] = ((O.x + 0.4, O.y - 0.6, 0.9), (O.x + 1.0, O.y + 14.0, 2.4), 20)
print("props_story3 ok; smile", fsm, "laugh", flg, "rain", fr0, "bloom", fb0, "bow", fbw)
