"""Vertical Instagram Reel (1080x1920) from a landscape episode/song video.
usage: make_reel.py in.mp4 out.mp4 "TITLE LINE" "Episode 4" [maxsec]
The landscape video sits in the middle over a blurred copy of itself; a header (channel logo + title) and a footer
(subscribe line) sit above/below the picture so no text ever covers a face. Videos longer than maxsec (default 175 s)
are cut and end on a 'Watch the FULL episode on YouTube' card."""
import sys, subprocess, json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out, title, sub = sys.argv[1:5]
maxsec = float(sys.argv[5]) if len(sys.argv) > 5 else 175.0
FONT = "/home/claude/bbf/assets/Fredoka.ttf"
def font(px):
    f = ImageFont.truetype(FONT, px)
    try: f.set_variation_by_name("Bold")
    except Exception: pass
    return f
INK = (34, 20, 70); YEL = (255, 210, 60); CYAN = (60, 190, 240); WHITE = (255, 255, 255)
def stroked(d, xy, s, f, fill, w):
    d.text(xy, s, font=f, fill=fill, anchor="mm", stroke_width=w, stroke_fill=INK)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode().strip())
cut = dur > maxsec + 2
T = min(dur, maxsec) if cut else dur
W, H = 1080, 1920; VH = 608; VY = (H - VH) // 2 - 60
tmp = out + ".d"; os.makedirs(tmp, exist_ok=True)
# header / footer overlay
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
logo = Image.open("/mnt/user-data/outputs/brobrosfun_logo.png").convert("RGBA").resize((230, 230))
mask = Image.new("L", (230, 230), 0); ImageDraw.Draw(mask).ellipse((0, 0, 229, 229), fill=255); logo.putalpha(mask)
ov.alpha_composite(logo, ((W - 230) // 2, VY - 560))
words = title.split(); lines = []; cur = ""
for w_ in words:
    if len(cur + " " + w_) > 18 and cur: lines.append(cur); cur = w_
    else: cur = (cur + " " + w_).strip()
lines.append(cur)
y = VY - 290 + (2 - len(lines)) * 40
for ln in lines[:3]:
    stroked(d, (W // 2, y), ln, font(84), YEL, 9); y += 92
stroked(d, (W // 2, VY - 40), sub, font(48), CYAN, 6)
stroked(d, (W // 2, VY + VH + 90), "Bro Bros Fun", font(64), WHITE, 7)
stroked(d, (W // 2, VY + VH + 175), "New video every day! Follow for more", font(44), YEL, 5)
ov.save(f"{tmp}/ov.png")
end = Image.new("RGBA", (W, H), (0, 0, 0, 0)); de = ImageDraw.Draw(end)
de.rounded_rectangle((70, VY + 120, W - 70, VY + VH - 120), 40, fill=(34, 20, 70, 225))
stroked(de, (W // 2, VY + VH // 2 - 50), "Watch the FULL video", font(70), YEL, 6)
stroked(de, (W // 2, VY + VH // 2 + 50), "on YouTube: Bro Bros Fun", font(58), WHITE, 6)
end.save(f"{tmp}/end.png")
fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=28:4,eq=brightness=-0.12:saturation=1.2[bg];"
      f"[0:v]scale={W}:{VH}[fg];[bg][fg]overlay=0:{VY}[a];[a][1:v]overlay=0:0[b];"
      f"[b][2:v]overlay=0:0:enable='gte(t,{T - 4.0:.2f})'[c];[c]fade=t=out:st={T - 0.6:.2f}:d=0.6,format=yuv420p[v]")
af = f"afade=t=out:st={T - 1.2:.2f}:d=1.2" if cut else "anull"
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", f"{tmp}/ov.png", "-i", f"{tmp}/end.png", "-filter_complex", fc + f";[0:a]{af}[aud]",
       "-map", "[v]", "-map", "[aud]", "-t", f"{T:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M",
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", out]
if not cut: cmd[cmd.index("[c]fade=t=out:st=%.2f:d=0.6,format=yuv420p[v]" % (T - 0.6)) if False else 0] = cmd[0]
subprocess.check_call(cmd)
print("reel", out, round(T, 1), "s", "cut" if cut else "full")
