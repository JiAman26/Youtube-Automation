"""Simple cleaner for AI-written text: removes stock AI words, filler openers, em dashes and hidden characters.
Plain Python, no extra files. If anything goes wrong it returns the text unchanged."""
import re
import unicodedata

SWAPS = {
    "delve into": "look at", "delves into": "looks at", "delving into": "looking at", "delve": "dig",
    "leverage": "use", "leverages": "uses", "leveraging": "using", "utilize": "use", "utilizes": "uses",
    "seamless": "smooth", "seamlessly": "smoothly", "robust": "solid", "crucial": "key", "pivotal": "key",
    "myriad": "many", "plethora": "lot", "tapestry": "mix", "game-changer": "big change",
    "cutting-edge": "new", "revolutionize": "change", "revolutionizes": "changes", "embark on": "start",
    "unlock": "open up", "unlocks": "opens up", "furthermore": "also", "moreover": "also",
    "additionally": "also", "in order to": "to", "showcase": "show", "showcases": "shows",
}
FILLERS = [
    "in conclusion", "it's worth noting that", "it is worth noting that", "it's important to note that",
    "it is important to note that", "needless to say", "without further ado", "in today's digital age",
    "in today's fast-paced world", "at the end of the day", "buckle up", "let that sink in",
]
CHARS = (("\u2014", ", "), ("\u2013", "-"), ("\u2018", "'"), ("\u2019", "'"),
         ("\u201c", '"'), ("\u201d", '"'), ("\u2026", "..."), ("\u00a0", " "))


def _keep_case(old, new):
    return new[:1].upper() + new[1:] if old[:1].isupper() else new


def humanize(text):
    if not isinstance(text, str) or not text.strip():
        return text
    try:
        t = text
        for a, b in CHARS:
            t = t.replace(a, b)
        t = "".join(ch for ch in t if unicodedata.category(ch) != "Cf")
        for f in FILLERS:
            t = re.sub(r"\b" + re.escape(f) + r"\b[,:]?\s*", "", t, flags=re.I)
        for old in sorted(SWAPS, key=len, reverse=True):
            t = re.sub(r"\b" + re.escape(old) + r"\b",
                       lambda m, n=SWAPS[old]: _keep_case(m.group(0), n), t, flags=re.I)
        t = re.sub(r"\s+", " ", t)
        t = re.sub(r"\s+([,.!?])", r"\1", t)
        t = re.sub(r",\s*,", ",", t).strip(" ,")
        t = re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
        return t or text
    except Exception:
        return text
