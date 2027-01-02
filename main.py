"""One batch: make videos + upload. SLOT (0,1,2) is set by the workflow. DRY_RUN=1 only creates files."""
import datetime, json, os, random
from content import build_plan, segments_for, key
from make_video import make_video
from make_thumbnail import make_thumbnail
from metadata import make_metadata

PER_BATCH = int(os.environ.get("VIDEOS_PER_BATCH", "2"))
BATCHES = int(os.environ.get("BATCHES_PER_DAY", "3"))
SLOT = int(os.environ.get("SLOT", "0"))
DRY = os.environ.get("DRY_RUN") == "1"
USED_FILE = "used.json"


def load_used():
    try:
        return json.load(open(USED_FILE))
    except Exception:
        return []


def pick_items(used):
    if os.environ.get("USE_AI") == "1":
        try:
            from generate import generate
            items = generate(PER_BATCH, used)
            if len(items) >= 1:
                return items[:PER_BATCH]
        except Exception as e:
            print("AI generation failed, using built-in content:", e)
    plan = build_plan()

    def last_seen(it):
        k = key(it)
        return max((i for i, u in enumerate(used) if u == k), default=-1)

    # never-used items first, then the ones used longest ago: the same video is never picked twice in a row
    order = sorted(range(len(plan)), key=lambda n: (last_seen(plan[n]), n))
    return [plan[n] for n in order[:PER_BATCH]]


def main():
    os.makedirs("out", exist_ok=True)
    used = load_used()
    items = pick_items(used)
    yt = None
    if not DRY:
        from upload import service, upload
        yt = service()
    day = datetime.date.today().toordinal()
    for i, item in enumerate(items):
        rng = random.Random(day * 1000 + SLOT * 10 + i)
        segs, pal = segments_for(item, rng)
        title, desc, tags, cat = make_metadata(item, rng)
        v, t = f"out/video_{i}.mp4", f"out/thumb_{i}.jpg"
        secs = make_video(segs, pal, v)
        make_thumbnail(segs, pal, t)
        print(f"Created ({secs:.1f}s):", title)
        if not DRY:
            print("Uploaded:", "https://youtu.be/" + upload(yt, v, t, title, desc, tags, "en", cat))
        used.append(key(item))                      # saved right after each video, so a crash cannot cause repeats
        json.dump(used[-300:], open(USED_FILE, "w"))


if __name__ == "__main__":
    main()
