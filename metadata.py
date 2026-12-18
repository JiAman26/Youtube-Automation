import re
from config import CHANNEL_NAME

PHONE = 60    # phones cut a title near here
LIMIT = 100   # YouTube refuses titles longer than this


def title_ok(t):
    """Returns (YouTube accepts it, it also looks good on a phone)."""
    if not t or len(t) > LIMIT or "<" in t or ">" in t:
        return False, False
    shouting = [w for w in re.findall(r"[A-Za-z']+", t) if len(w) > 2 and w.isupper()]
    return True, len(t) <= PHONE and len(shouting) <= 2


def pick_title(cands):
    """First title that is fine for YouTube and a phone; else the first YouTube accepts; else a trimmed one."""
    accepted = None
    for t in cands:
        t = " ".join(t.split())
        ok, nice = title_ok(t)
        if ok and nice:
            return t
        if ok and accepted is None:
            accepted = t
    if accepted:
        return accepted
    return " ".join(cands[-1].split())[:97].rstrip() + "..."


def make_metadata(item, rng):
    tech = item.get("cat") == "tech"
    if item["type"] == "fact":
        topic = item["hook"]
        cands = [topic, f"Did you know? {topic}"]
        if rng.random() < 0.4:
            cands.reverse()
        title = pick_title(cands)
        tags = ["facts", "did you know", "fun facts", "learn something new", "interesting facts"]
        extra = "#facts #didyouknow"
    else:
        topic = item["q"]
        prefixes = ["Quiz:", "Can you answer this?", "Quick quiz:"]
        rng.shuffle(prefixes)
        title = pick_title([f"{p} {topic}" for p in prefixes] + [topic])
        tags = ["quiz", "trivia", "general knowledge", "test yourself", "brain teaser"]
        extra = "#quiz #trivia"
    if tech:
        tags += ["tech", "technology", "tech facts", "computers", "coding", "IT", "networking", "cybersecurity"]
        extra += " #tech #technology #IT #networking"
    kind = "fact" if item["type"] == "fact" else "quiz"
    desc = (f"{topic}\n\nA quick 20 second {kind} for curious people of all ages. "
            f"Follow {CHANNEL_NAME} for new ones every day!\n\n#shorts " + extra)
    tags += ["shorts", "education", CHANNEL_NAME.lower()]
    return title, desc, tags, ("28" if tech else "27")
