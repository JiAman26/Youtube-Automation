"""Renders a ~20s vertical video from segments: animated text + voice. Needs ffmpeg/ffprobe."""
import os, shutil, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
from content import PALETTES, ACCENTS

W, H, FPS, TEMPO = 720, 1280, 12, 1.1
# Use REGULAR fonts instead of bold - changed from bold to regular font files
FONT_PATHS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"]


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
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def fit(d, text, maxw, maxh, hi=60, lo=30):
    # Reduced max size from 100 to 60, min from 40 to 30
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
        d.text((cx - w / 2, y), line, font=f, fill=fill, stroke_width=max(2, size // 18), stroke_fill=(255, 255, 255))
        y += size * 1.3


def draw_frame(bg, seg, t, progress):
    img = bg.copy()
    d = ImageDraw.Draw(img)
