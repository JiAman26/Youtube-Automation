"""Renders ~20s vertical video: clean light background, typewriter text, natural free voice. Needs ffmpeg."""
import asyncio, math, os, random, shutil, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
from content import PALETTES, ACCENTS
from config import CHANNEL_NAME, VOICE

try:
    import art3d
except Exception as _e:  # the video still works without the 3D art
    art3d = None
    print('3D art not available:', _e)

W, H, FPS = 720, 1280, 12
FONT_PATHS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "C:/Windows/Fonts/arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]
_rnd = random.Random(5)
DOTS = [(_rnd.random() * W, _rnd.random() * H, _rnd.uniform(25, 70), _rnd.uniform(3, 7)) for _ in range(12)]


def font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def gradient(c1, c2, w=W, h=H):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        f = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * f) for i in range(3)))
    return img


def wrap(d, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            test = (cur + " " + word).strip()
            if d.textlength(test, font=f) <= maxw or not cur:
                cur = test
            else:
                lines.append(cur); cur = word
        lines.append(cur)
    return lines


def fit(d, text, maxw, maxh, hi=100, lo=40):
    for size in range(hi, lo - 1, -4):
        f = font(size)
        lines = wrap(d, text, f, maxw)
        if len(lines) * size * 1.3 <= maxh:
            return f, lines, size
    f = font(lo)
    return f, wrap(d, text, f, maxw), lo


def draw_text_block(d, text, cx, top, maxw, maxh, fill, hi=100, frac=1.0):
    """frac < 1 gives a typewriter reveal; layout is fixed from the full text so nothing jumps."""
    f, lines, size = fit(d, text, maxw, maxh, hi)
    show = int(sum(len(l) for l in lines) * frac + 0.999)
    y = top + (maxh - len(lines) * size * 1.3) / 2
    for line in lines:
        w = d.textlength(line, font=f)
        part = line[:max(0, show)]
        show -= len(line)
        if part:
            d.text((cx - w / 2, y), part, font=f, fill=fill, stroke_width=max(2, size // 16), stroke_fill=(20, 20, 30))
        y += size * 1.3


def draw_bg(src, accent, t, clean=True):
    """Clean light background with subtle movement for quiz style."""
    img = src.copy()
    d = ImageDraw.Draw(img)

    if clean:
        # Very subtle horizontal lines + soft floating dots (much cleaner than before)
        sp = 90
        off = int(t * 18) % sp
        for y in range(-sp, H, sp):
            yy = y + off
            if 0 <= yy < H:
                col = tuple(min(255, c + 8) for c in src.getpixel((2, yy)))
                d.line([(0, yy), (W, yy)], fill=col, width=1)
        for i, (x0, y0, speed, r) in enumerate(DOTS):
            x = x0 + math.sin(t * 0.7 + i) * 12
            y = (y0 - t * speed * 0.6) % H
            alpha_col = tuple(min(255, (accent[k] + src.getpixel((int(x) % W, int(y)))[k]) // 3) for k in range(3))
            d.ellipse([x - r*0.7, y - r*0.7, x + r*0.7, y + r*0.7], fill=alpha_col)
    else:
        # original busier style kept as fallback
        sp = 80
        off = int(t * 28) % sp
        for y in range(-sp, H, sp):
            yy = y + off
            if 0 <= yy < H:
                col = tuple(min(255, c + 22) for c in src.getpixel((2, yy)))
                d.line([(0, yy), (W, yy)], fill=col, width=2)
        for x in range(0, W, sp):
            col = tuple(min(255, c + 16) for c in src.getpixel((x, H // 2)))
            d.line([(x, 0), (x, H)], fill=col, width=2)
        for i, (x0, y0, speed, r) in enumerate(DOTS):
            x = x0 + math.sin(t * 0.9 + i) * 22
            y = (y0 - t * speed) % H
            col = tuple((accent[k] + src.getpixel((int(x) % W, int(y)))[k]) // 2 for k in range(3))
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    return img


def paste_art(img, accent, seg, t, art):
    """Mascot (bottom left, talks while the voice speaks) and topic icon (bottom right)."""
    gt = seg.get("gt", 0) + t
    blink = (gt % 3.2) < 0.16
    talking = bool(seg.get("say"))
    idx = int(gt * 9) % 4 if talking else -1
    key = (idx, blink)
    if key not in art["m"]:
        mouth = [0.15, 0.9, 0.4, 0.75][idx] if talking else None
        art["m"][key] = art3d.mascot_sprite(accent, mouth, blink, 230)
    m = art["m"][key]
    bob = int(math.sin(gt * 3) * 8)
    img.paste(m, (24, 965 + bob), m)
    ic = art["icon"]
    img.paste(ic, (W - ic.width - 24, 962 - bob // 2), ic)


def draw_frame(src, accent, seg, t, dur, progress, art=None, clean=True):
    img = draw_bg(src, accent, seg.get("gt", 0) + t, clean=clean)
    d = ImageDraw.Draw(img)

    # progress bar
    d.rectangle([0, 0, int(W * progress), 12], fill=accent)

    slide = int((1 - min(1, t / 0.25)) ** 2 * 50)
    st = seg["style"]
    badge = seg.get("badge")

    if badge:
        bf = font(30)
        bw = d.textlength(badge, font=bf)
        d.rounded_rectangle([36, 36, 36 + bw + 40, 92], radius=26, fill=accent)
        d.text((56, 46), badge, font=bf, fill=(255, 255, 255))

    if st == "count":
        lab = font(52)
        s = "THINK FAST"
        d.text(((W - d.textlength(s, font=lab)) / 2, 320), s, font=lab, fill=(40, 40, 50))
        big = font(380)
        n = seg["text"]
        d.text(((W - d.textlength(n, font=big)) / 2, 430 + slide), n, font=big, fill=accent, stroke_width=8, stroke_fill=(20, 20, 30))
    else:
        # Dark text on light background for better readability (like the reference)
        color = accent if st in ("hook", "answer", "cta") else (25, 25, 35)
        frac = min(1.0, t / max(0.5, dur * 0.55)) if st == "body" else 1.0
        draw_text_block(d, seg["text"], W // 2, 140 + slide, W - 100, 780, color, hi=92 if st != "body" else 80, frac=frac)

    if art:
        try:
            paste_art(img, accent, seg, t, art)
        except Exception:
            pass

    sm = font(32)
    d.text(((W - d.textlength(CHANNEL_NAME, font=sm)) / 2, 1225), CHANNEL_NAME, font=sm, fill=(80, 80, 90))
    return img


def audio_dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", path])
    return float(out.decode().strip())


def run(cmd):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + cmd, check=True)


def tts(text, mp3):
    """Natural free voice via edge-tts; falls back to gTTS if blocked. Returns playback tempo."""
    try:
        import edge_tts
        asyncio.run(edge_tts.Communicate(text, VOICE).save(mp3))
        if os.path.getsize(mp3) > 1000:
            return 1.05
    except Exception as e:
        print("edge-tts failed, using gTTS:", e)
    from gtts import gTTS
    gTTS(text, lang="en", tld="com").save(mp3)
    return 1.1


def make_video(segments, pal_idx, out_path):
    work = tempfile.mkdtemp()
    fake = os.environ.get("FAKE_TTS") == "1"  # offline layout test: silent audio
    try:
        c1, c2 = PALETTES[pal_idx]
        accent = ACCENTS[pal_idx]
        src = gradient(c1, c2)
        art = None
        if art3d:
            try:
                art = {"icon": art3d.icon_sprite(segments[0].get("icon", "bulb"), accent, 330), "m": {}}
            except Exception as e:
                print("3D art skipped:", e)

        # Use clean light style by default (matches reference video better)
        clean_style = True

        wavs, durs = [], []
        for i, seg in enumerate(segments):
            wav = os.path.join(work, f"s{i}.wav")
            if seg.get("say") and not fake:
                mp3 = os.path.join(work, f"s{i}.mp3")
                tempo = tts(seg["say"], mp3)
                dur = max(seg["min"], audio_dur(mp3) / tempo + 0.5)
                run(["-i", mp3, "-af", f"atempo={tempo},apad", "-t", f"{dur:.2f}", "-ar", "44100", "-ac", "2", wav])
            else:
                dur = max(seg["min"], len((seg.get("say") or "").split()) * 0.35 + 0.5) if fake else seg["min"]
                run(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{dur:.2f}", wav])
            wavs.append(wav); durs.append(dur)

        total_t = sum(durs)
        n, elapsed = 0, 0.0
        for seg, dur in zip(segments, durs):
            seg["gt"] = elapsed
            for f in range(max(1, round(dur * FPS))):
                t = f / FPS
                draw_frame(src, accent, seg, t, dur, (elapsed + t) / total_t, art, clean=clean_style).save(
                    os.path.join(work, f"f{n:05d}.jpg"), quality=90)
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
