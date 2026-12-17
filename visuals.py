
"""AI cartoon image generation using Pollinations Classic."""

import os
import time
import urllib.error
import urllib.parse
import urllib.request

from pathlib import Path
from PIL import Image, ImageDraw

from content import scene_prompts, PALETTES

BASE_URL = "https://image.pollinations.ai/prompt/"

WAIT_SECONDS = int(
    os.environ.get("IMAGE_WAIT_SECONDS", "46")
)

_last_request = 0.0


def fallback_image(path, index):
    c1, c2 = PALETTES[index % len(PALETTES)]

    img = Image.new("RGB", (432, 768))
    draw = ImageDraw.Draw(img)

    for y in range(768):
        f = y / 768
        color = tuple(
            int(c1[k] * (1-f) + c2[k] * f)
            for k in range(3)
        )
        draw.line((0, y, 432, y), fill=color)

    draw.ellipse(
        (95, 210, 337, 452),
        fill=(255, 220, 100),
        outline=(20, 20, 30),
        width=8
    )

    draw.ellipse((160, 280, 190, 320), fill=(20, 20, 30))
    draw.ellipse((240, 280, 270, 320), fill=(20, 20, 30))

    draw.arc(
        (165, 315, 270, 390),
        0, 180,
        fill=(20, 20, 30),
        width=8
    )

    img.save(path, "JPEG", quality=88)


def download_image(prompt, destination):
    global _last_request

    now = time.time()

    wait = WAIT_SECONDS - (now - _last_request)

    if _last_request and wait > 0:
        print(f"Waiting {int(wait)} seconds for image API...")
        time.sleep(wait)

    params = urllib.parse.urlencode({
        "width": 432,
        "height": 768
    })

    url = (
        BASE_URL
        + urllib.parse.quote(prompt, safe="")
        + "?"
        + params
    )

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "YouTube-Cartoon-Automation/1.0"
        }
    )

    for attempt in range(3):
        try:
            with urllib.request.urlopen(
                request,
                timeout=180
            ) as response:

                content_type = response.headers.get(
                    "Content-Type", ""
                )

                data = response.read()

                _last_request = time.time()

                if not content_type.startswith("image/"):
                    raise RuntimeError(
                        "API did not return an image"
                    )

                if len(data) < 5000:
                    raise RuntimeError(
                        "Image response was too small"
                    )

                with open(destination, "wb") as f:
                    f.write(data)

                return

        except urllib.error.HTTPError as error:

            _last_request = time.time()

            if error.code in (402, 429) and attempt < 2:

                retry = error.headers.get(
                    "Retry-After", "50"
                )

                try:
                    delay = max(50, int(retry))
                except ValueError:
                    delay = 50

                print(
                    f"Image API limit reached. Waiting {delay}s"
                )

                time.sleep(delay)
                continue

            raise


def generate_scene_images(item, output_dir):

    Path(output_dir).mkdir(
        parents=True,
        exist_ok=True
    )

    paths = []
    prompts = scene_prompts(item)

    for index, prompt in enumerate(prompts):

        path = os.path.join(
            output_dir,
            f"scene_{index}.jpg"
        )

        try:
            download_image(prompt, path)

            print(
                f"Generated cartoon scene {index + 1}/3"
            )

        except Exception as error:

            print(
                f"Scene generation failed: {error}"
            )

            print("Using fallback image.")

            fallback_image(path, index)

        paths.append(path)

    return paths
