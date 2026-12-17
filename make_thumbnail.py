
from PIL import Image

from make_video import cover, draw_caption
from content import ACCENTS


def make_thumbnail(
    segments,
    pal_idx,
    out_path,
    image_paths=None
):

    if image_paths:
        try:
            img = Image.open(
                image_paths[0]
            ).convert("RGB")
        except Exception:
            img = Image.new(
                "RGB",
                (720, 1280),
                (35, 30, 70)
            )
    else:
        img = Image.new(
            "RGB",
            (720, 1280),
            (35, 30, 70)
        )

    img = cover(img, 1.0)

    draw_caption(
        img,
        segments[0]["text"],
        ACCENTS[pal_idx],
        "hook"
    )

    img.save(
        out_path,
        quality=92
    )
