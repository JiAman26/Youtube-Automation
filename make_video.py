
"""Create vertical cartoon videos with AI images and voiceover."""

import os
import shutil
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

from content import PALETTES, ACCENTS

W, H, FPS = 720, 1280, 12

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf"
]


def font(size):
    for path in FONT_PATHS:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)

    return ImageFont.load_default()


def wrap(draw, text, f, maxw):
    lines = []

    for para in text.split("\n"):
        current = ""

        for word in para.split():
            test = (current + " " + word).strip()

            if draw.textlength(test, font=f) <= maxw or not current:
                current = test
            else:
                lines.append(current)
                current = word

        lines.append(current)

    return lines


def draw_caption(img, text, accent, style):
    d = ImageDraw.Draw(img, "RGBA")

    f = font(54 if style == "hook" else 43)

    lines = wrap(d, text, f, W - 100)

    line_h = 62
    box_h = min(390, len(lines) * line_h + 54)

    top = H - box_h - 150

    d.rounded_rectangle(
        (35, top, W-35, top+box_h),
        radius=28,
        fill=(0, 0, 0, 165),
        outline=(255, 255, 255, 90),
        width=2
    )

    y = top + 25

    color = (
        accent
        if style in ("hook", "punchline", "cta")
        else (255, 255, 255)
    )

    for line in lines:
        tw = d.textlength(line, font=f)

        d.text(
            ((W-tw)/2, y),
            line,
            font=f,
            fill=color,
            stroke_width=2,
            stroke_fill=(0, 0, 0, 255)
        )

        y += line_h


def cover(image, zoom):
    iw, ih = image.size

    scale = max(W / iw, H / ih) * zoom

    nw = int(iw * scale)
    nh = int(ih * scale)

    image = image.resize(
        (nw, nh),
        Image.Resampling.LANCZOS
    )

    left = max(0, (nw-W)//2)
    top = max(0, (nh-H)//2)

    return image.crop(
        (left, top, left+W, top+H)
    )


def run_ffmpeg(args):
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error"] + args,
        check=True
    )


def audio_duration(path):
    result = subprocess.check_output([
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "csv=p=0",
        path
    ])

    return float(result.decode().strip())


def make_video(segments, pal_idx, out_path, image_paths=None):

    work = tempfile.mkdtemp(
        prefix="cartoon_short_"
    )

    try:
        accent = ACCENTS[pal_idx]

        scene_images = []

        for path in image_paths or []:
            try:
                scene_images.append(
                    Image.open(path).convert("RGB")
                )
            except Exception:
                pass

        if not scene_images:
            scene_images = [
                Image.new(
                    "RGB",
                    (W, H),
                    PALETTES[pal_idx][0]
                )
            ]

        audio_files = []
        durations = []

        for i, seg in enumerate(segments):

            audio = os.path.join(
                work,
                f"audio_{i}.mp3"
            )

            if seg.get("say"):

                from gtts import gTTS

                gTTS(
                    seg["say"],
                    lang="en",
                    tld="com"
                ).save(audio)

                dur = max(
                    float(seg.get("min", 2.5)),
                    audio_duration(audio) + 0.25
                )

            else:
                dur = float(seg.get("min", 2.5))

                audio = os.path.join(
                    work,
                    f"silent_{i}.mp3"
                )

                run_ffmpeg([
                    "-f", "lavfi",
                    "-i", "anullsrc=r=44100:cl=stereo",
                    "-t", str(dur),
                    "-q:a", "9",
                    audio
                ])

            audio_files.append(audio)
            durations.append(dur)

        total = sum(durations)
        frame_no = 0
        elapsed = 0.0

        for seg, dur in zip(segments, durations):

            scene_idx = min(
                int(seg.get("scene_index", 0)),
                len(scene_images)-1
            )

            source = scene_images[scene_idx]

            frame_count = max(
                1,
                round(dur * FPS)
            )

            for frame in range(frame_count):

                progress = frame / max(
                    1,
                    frame_count-1
                )

                zoom = 1.0 + 0.10 * progress

                canvas = cover(source, zoom)

                d = ImageDraw.Draw(canvas, "RGBA")

                d.rectangle(
                    (0, 0, W, 12),
                    fill=(0, 0, 0, 110)
                )

                d.rectangle(
                    (
                        0,
                        0,
                        int(
                            W * min(
                                1,
                                (elapsed + progress*dur) / total
                            )
                        ),
                        12
                    ),
                    fill=accent
                )

                draw_caption(
                    canvas,
                    seg["text"],
                    accent,
                    seg["style"]
                )

                canvas.save(
                    os.path.join(
                        work,
                        f"frame_{frame_no:05d}.jpg"
                    ),
                    quality=88
                )

                frame_no += 1

            elapsed += dur

        concat_file = os.path.join(
            work,
            "audio_list.txt"
        )

        with open(concat_file, "w", encoding="utf-8") as f:
            for path in audio_files:
                f.write(
                    "file '" + path.replace("'", "'\\''") + "'\n"
                )

        audio_all = os.path.join(
            work,
            "audio_all.mp3"
        )

        run_ffmpeg([
            "-f", "concat",
            "-safe", "0",
            "-i", concat_file,
            "-c", "copy",
            audio_all
        ])

        run_ffmpeg([
            "-framerate", str(FPS),
            "-i", os.path.join(work, "frame_%05d.jpg"),
            "-i", audio_all,
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "128k",
            "-shortest",
            "-movflags", "+faststart",
            out_path
        ])

        return total

    finally:
        shutil.rmtree(
            work,
            ignore_errors=True
        )
