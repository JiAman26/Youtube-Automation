"""Optional: ask Claude for fresh facts/quizzes so the channel never runs out. Needs ANTHROPIC_API_KEY.
AI can be wrong, so the prompt demands well-established facts only. Spot-check the output now and then."""
import json, os

MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5")


def valid(it):
    try:
        if it["type"] == "fact":
            return isinstance(it["hook"], str) and 1 <= len(it["lines"]) <= 3 and sum(len(l.split()) for l in it["lines"]) <= 45
        return (isinstance(it["q"], str) and len(it["options"]) == 3 and it["answer"] in (0, 1, 2)
                and isinstance(it["explain"], str))
    except Exception:
        return False


def generate(n, avoid):
    import anthropic
    client = anthropic.Anthropic()
    prompt = f"""Create {n} items for a YouTube Shorts channel for ages 13-25 (about half "fact", half "quiz").
Topics: science, space, animals, history, technology, money basics, study and productivity, sleep and focus, geography.
Rules: only well-established, easily verifiable facts. No politics, no dangerous challenges, nothing sexual,
hateful or medical advice. Money items must be general education only. Do not reuse these topics: {avoid[-80:]}
Return ONLY a JSON array, no markdown. Formats:
{{"type":"fact","hook":"max 8 words","lines":["sentence","sentence"]}}  (all lines together max 40 words)
{{"type":"quiz","q":"question","options":["a","b","c"],"answer":0,"explain":"one short sentence"}}"""
    r = client.messages.create(model=MODEL, max_tokens=3000, messages=[{"role": "user", "content": prompt}])
    text = r.content[0].text.strip().strip("`")
    if text.startswith("json"):
        text = text[4:]
    return [it for it in json.loads(text) if valid(it)]
