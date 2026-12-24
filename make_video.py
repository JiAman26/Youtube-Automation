"""Renders a ~20s vertical video from segments: animated text + voice. Needs ffmpeg/ffprobe."""
import os, shutil, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
from content import PALETTES, ACCENTS

W, H, FPS, TEMPO = 720, 1280, 12, 1.1
FONT_PATHS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"]

# Design Constants for the "Parchment" look
BG_COLOR = (245, 235, 200) # Parchment/Cream background
FRAME_COLOR = (100, 60, 40) # Brown frame color
TEXT_COLOR = (0, 0, 0)     # Black text

def font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)

def draw_framed_box(d, box, fill, outline, width=5):
    """Helper to draw a box with a border."""
    d.rectangle(box, fill=fill, outline=outline, width=width)

def wrap(d, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            test = (cur + " " + word).strip()
            if d.textlength(test, font=f) <= maxw or not cur:
                cur = test
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines

def fit(d, text, maxw, maxh, hi=60, lo=30):
    for size in range(hi, lo - 1, -4):
        f = font(size)
        lines = wrap(d, text, f, maxw)
        if len(lines) * size * 1.3 <= maxh:
            return f, lines, size
    f = font(lo)
    return f, wrap(d, text, f, maxw), lo

def draw_text_block(d, text, cx, top, maxw, maxh, fill, hi=60):
    f, lines, size = fit(d, text, maxw, maxh, hi)
    total = len(lines) * size * 1.3
    y = top + (maxh - total) / 2
    for line in lines:
        w = d.textlength(line, font=f)
        # Using white stroke for contrast on black text
        d.text((cx - w / 2, y), line, font=f, fill=fill, stroke_width=max(2, size // 18), stroke_fill=(255, 255, 255))
        y += size * 1.3

def draw_frame(bg, seg, t, progress):
    img = bg.copy()
    d = ImageDraw.Draw(img)
    
    # Progress bar
    d.rectangle([0, 0, W, 14], fill=(200, 200, 200)) 
    d.rectangle([0, 0, int(W * progress), 14], fill=(0, 0, 0))
    
    slide = int((1 - min(1, t / 0.25)) ** 2 * 60)
    st = seg["style"]

    if st == "count":
        lab = font(48)
        s = "THINK FAST"
        d.text(((W - d.textlength(s, font=lab)) / 2, 330), s, font=lab, fill=TEXT_COLOR)
        big = font(300)
        n = seg["text"]
        d.text(((W - d.textlength(n, font=big)) / 2, 440 + slide), n, font=big, fill=TEXT_COLOR, stroke_width=8, stroke_fill=(255, 255, 255))
    else:
        # Draw frame box for quiz elements
        if st in ["hook", "body", "answer"]:
            box_coords = [50, 200 + slide, 670, 600 + slide]
            draw_framed_box(d, box_coords, fill=(255, 255, 255), outline=FRAME_COLOR, width=6)
            
            # Draw Text centered inside
            draw_text_block(d, seg["text"], W / 2, 220 + slide, W - 120, 360, TEXT_COLOR, hi=56)

    # Tag at bottom
    sm = font(28)
    tag = "@Trending"
    d.text(((W - d.textlength(tag, font=sm)) / 2, 1190), tag, font=sm, fill=TEXT_COLOR)
    return img

def audio_dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", path])
    return float(out.decode().strip())

def run(cmd):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + cmd, check=True)

def make_video(segments, pal_idx, out_path):
    work = tempfile.mkdtemp()
    fake = os.environ.get("FAKE_TTS") == "1"
    try:
        bg = Image.new("RGB", (W, H), BG_COLOR) # Parchment background
        wavs, durs = [], []
        
        for i, seg in enumerate(segments):
            wav = os.path.join(work, f"s{i}.wav")
            if seg.get("say") and not fake:
                from gtts import gTTS
                mp3 = os.path.join(work, f"s{i}.mp3")
                gTTS(seg["say"], lang="en", tld="com").save(mp3)
                dur = max(seg["min"], audio_dur(mp3) / TEMPO + 0.5)
                run(["-i", mp3, "-af", f"atempo={TEMPO},apad", "-t", f"{dur:.2f}", "-ar", "44100", "-ac", "2", wav])
            else:
                dur = max(seg["min"], len((seg.get("say") or "").split()) * 0.35 + 0.5) if fake else seg["min"]
                run(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{dur:.2f}", wav])
            wavs.append(wav); durs.append(dur)
            
        total_t = sum(durs)
        n = 0
        elapsed = 0.0
        for seg, dur in zip(segments, durs):
            frames = max(1, round(dur * FPS))
            for f in range(frames):
                t = f / FPS
                draw_frame(bg, seg, t, (elapsed + t) / total_t).save(os.path.join(work, f"f{n:05d}.jpg"), quality=88)
                n += 1
            elapsed += dur
        
        lst = os.path.join(work, "list.txt")
        with open(lst, "w") as fh:
            fh.writelines(f"file '{w}'\n" for w in wavs)
        audio = os.path.join(work, "audio.wav")
        run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", audio])
        run(["-framerate", str(FPS), "-i", os.path.join(work, "f%05d.jpg"), "-i", audio,
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out_path])
        return total_t
    finally:
        shutil.rmtree(work, ignore_errors=True)
