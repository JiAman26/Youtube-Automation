"""Optional fresh content from AI. Uses GEMINI_API_KEY (free tier) if set, else ANTHROPIC_API_KEY.
AI can be wrong: the prompt demands well-established facts only. Spot-check weekly."""
import json, os

ICONS = ("server", "firewall", "router", "network", "iot", "cpu", "cloud", "shield", "globe", "planet", "bulb")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash")
CLAUDE_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5")


def valid(it):
    try:
        if it["type"] == "fact":
            ok = isinstance(it["hook"], str) and 1 <= len(it["lines"]) <= 3 and sum(len(l.split()) for l in it["lines"]) <= 45
        else:
            ok = (isinstance(it["q"], str) and len(it["options"]) == 3 and it["answer"] in (0, 1, 2)
                  and isinstance(it["explain"], str))
        if ok:
            it["cat"] = "tech" if it.get("cat") == "tech" else "general"
            if it.get("icon") not in ICONS:
                it.pop("icon", None)
        return ok
    except Exception:
        return False


def polish(it):
    """Strip AI tells (stock words, em dashes, hidden characters) from the text people hear and read."""
    from textclean import humanize
    if it["type"] == "fact":
        it["hook"] = humanize(it["hook"])
        it["lines"] = [humanize(l) for l in it["lines"]]
    else:
        it["q"] = humanize(it["q"])
        it["explain"] = humanize(it["explain"])
    return it


def prompt(n, avoid):
    return f"""Create {n} items for a YouTube Shorts channel called Knowledgeable Vibe. Audience: everyone, all ages, family friendly.
About 70 percent should be technology: IT basics, computer networks (IP, DNS, routers, switches, Wi-Fi), servers and data centers,
firewalls and cybersecurity basics, IoT (smart devices), cloud, internet history, coding ideas, hardware. The rest general knowledge
(science, space, animals, history, geography, study tips). About half "fact", half "quiz".
Rules: only well-established, easily verifiable facts. No politics, no dangerous challenges, nothing sexual, hateful or scary, no medical advice.
Do not explain how to attack or break into systems; security items are defensive and general. Do not reuse these topics: {avoid[-80:]}
Return ONLY a JSON array, no markdown. Optional "icon" must be one of: server, firewall, router, network, iot, cpu, cloud, shield, globe, planet, bulb.
Formats:
{{"type":"fact","cat":"tech or general","icon":"...","hook":"max 8 words","lines":["sentence","sentence"]}}  (all lines together max 40 words)
{{"type":"quiz","cat":"tech or general","icon":"...","q":"question","options":["a","b","c"],"answer":0,"explain":"one short sentence"}}"""


def generate(n, avoid):
    p = prompt(n, avoid)
    if os.environ.get("GEMINI_API_KEY"):
        from google import genai
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        text = client.models.generate_content(model=GEMINI_MODEL, contents=p).text
    elif os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic
        r = anthropic.Anthropic().messages.create(model=CLAUDE_MODEL, max_tokens=3000,
                                                  messages=[{"role": "user", "content": p}])
        text = r.content[0].text
    else:
        return []
    text = text[text.index("["): text.rindex("]") + 1]
    return [polish(it) for it in json.loads(text) if valid(it)]
