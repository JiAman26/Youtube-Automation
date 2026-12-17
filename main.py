
"""Create AI-cartoon-scene comedy Shorts and upload them."""

import datetime
import json
import os
import random

from content import build_plan, segments_for, key
from visuals import generate_scene_images
from make_video import make_video
from make_thumbnail import make_thumbnail
from metadata import make_metadata

PER_BATCH = int(
    os.environ.get("VIDEOS_PER_BATCH", "1")
)

SLOT = int(
    os.environ.get("SLOT", "0")
)

DRY = os.environ.get("DRY_RUN") == "1"

USED_FILE = "used.json"


def load_used():

    try:
        with open(
            USED_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

            return data if isinstance(data, list) else []

    except Exception:
        return []


def pick_items(used):

    if (
        os.environ.get("USE_AI") == "1"
        and os.environ.get("ANTHROPIC_API_KEY")
    ):

        try:
            from generate import generate

            items = generate(
                PER_BATCH,
                used
            )

            if items:
                return items[:PER_BATCH]

        except Exception as exc:
            print(
                "Claude generation failed. "
                "Using built-in comedy:",
                exc
            )

    plan = [
        x for x in build_plan()
        if key(x) not in used
    ]

    if len(plan) < PER_BATCH:
        plan = build_plan()

    random.Random(
        datetime.date.today().toordinal() + SLOT
    ).shuffle(plan)

    return plan[:PER_BATCH]


def main():

    os.makedirs(
        "out",
        exist_ok=True
    )

    used = load_used()

    items = pick_items(used)

    yt = None

    if not DRY:
        from upload import service, upload
        yt = service()

    day = datetime.date.today().toordinal()

    for i, item in enumerate(items):

        rng = random.Random(
            day * 1000 + SLOT * 10 + i
        )

        segments, palette = segments_for(
            item,
            rng
        )

        title, desc, tags = make_metadata(
            item,
            rng
        )

        scene_dir = os.path.join(
            "out",
            f"scenes_{i}"
        )

        scene_images = generate_scene_images(
            item,
            scene_dir
        )

        video_path = os.path.join(
            "out",
            f"video_{i}.mp4"
        )

        thumb_path = os.path.join(
            "out",
            f"thumb_{i}.jpg"
        )

        seconds = make_video(
            segments,
            palette,
            video_path,
            scene_images
        )

        make_thumbnail(
            segments,
            palette,
            thumb_path,
            scene_images
        )

        print(
            f"Created ({seconds:.1f}s):",
            title
        )

        if not DRY:

            video_id = upload(
                yt,
                video_path,
                thumb_path,
                title,
                desc,
                tags
            )

            print(
                "Uploaded:",
                "https://youtu.be/" + video_id
            )

        used.append(key(item))

    with open(
        USED_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            used[-300:],
            f,
            ensure_ascii=False,
            indent=2
        )


if __name__ == "__main__":
    main()
