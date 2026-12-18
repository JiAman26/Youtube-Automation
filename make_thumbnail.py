import os
from PIL import ImageDraw
from make_video import gradient, draw_text_block
from content import PALETTES, ACCENTS

try:
    import art3d
except Exception:
    art3d = None


def make_thumbnail(segments, pal_idx, out_path):
    c1, c2 = PALETTES[pal_idx]
    accent = ACCENTS[pal_idx]
    img = gradient(c1, c2, 1280, 720)
    d = ImageDraw.Draw(img)
    text = segments[0]["text"].upper()
    draw_text_block(d, text, 380, 40, 680, 640, accent, hi=130)
    if art3d:
        try:
            icon = art3d.icon_sprite(segments[0].get("icon", "bulb"), accent, 460)
            img.paste(icon, (770, 30), icon)
            m = art3d.mascot_sprite(accent, 0.7, False, 320)
            img.paste(m, (950, 390), m)
        except Exception:
            pass
    for q in (92, 85, 75, 60):          # YouTube needs thumbnails under 2 MB
        img.save(out_path, quality=q)
        if os.path.getsize(out_path) < 2 * 1024 * 1024:
            break
