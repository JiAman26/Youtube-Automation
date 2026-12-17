from PIL import ImageDraw
from make_video import gradient, draw_text_block
from content import PALETTES, ACCENTS


def make_thumbnail(segments, pal_idx, out_path):
    c1, c2 = PALETTES[pal_idx]
    img = gradient(c1, c2, 1280, 720)
    d = ImageDraw.Draw(img)
    text = segments[0]["text"].upper()
    draw_text_block(d, text, 640, 60, 1120, 600, ACCENTS[pal_idx], hi=130)
    img.save(out_path, quality=92)
