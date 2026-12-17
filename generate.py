
"""Optional Claude-powered original comedy story generation."""

import json
import os

MODEL = os.environ.get(
    "ANTHROPIC_MODEL",
    "claude-sonnet-5-5"
)

CATEGORIES = [
    "animated_story",
    "funny_conversation",
    "unexpected_twist",
    "narrated_comedy"
]


def valid(item):
    try:
        return (
            item.get("type") == "comedy"
            and item.get("category") in CATEGORIES
            and isinstance(item.get("hook"), str)
            and 3 <= len(item["hook"].split()) <= 10
            and isinstance(item.get("character"), str)
            and 8 <= len(item["character"].split()) <= 45
            and isinstance(item.get("beats"), list)
            and len(item["beats"]) == 3
            and all(
                isinstance(x, str) and 5 <= len(x.split()) <= 28
                for x in item["beats"]
            )
        )
    except Exception:
        return False


def generate(n, avoid):
    import anthropic

    client = anthropic.Anthropic(
        api_key=os.environ["ANTHROPIC_API_KEY"]
    )

    prompt = f"""
Create exactly {n} original clean-comedy YouTube Shorts stories.

Mix these categories evenly:
animated_story, funny_conversation,
unexpected_twist, narrated_comedy.

AUDIENCE:
Broad/general audience.
Clean humor suitable for family viewing.
Do not write specifically for toddlers.

Each story must have:
1. One original cartoon character.
2. A detailed visual character description.
3. A short interesting hook.
4. Exactly three spoken story beats.
5. A funny ending.

Avoid:
- Profanity
- Sexual content
- Hate and bullying
- Dangerous pranks
- Graphic violence
- Real-person impersonation
- Copyrighted cartoon characters

Avoid these previous topics:
{json.dumps(avoid[-100:], ensure_ascii=False)}

Return ONLY a JSON array.

Use this exact structure:

{{
  "type": "comedy",
  "category": "animated_story",
  "hook": "Short opening",
  "character": "Detailed cartoon character description",
  "beats": [
    "First scene narration",
    "Second scene narration",
    "Funny final punchline"
  ]
}}

No Markdown or explanations.
"""

    response = client.messages.create(
        model=MODEL,
        max_tokens=2500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    raw = response.content[0].text.strip()

    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    data = json.loads(raw)

    if not isinstance(data, list):
        raise ValueError("Claude response was not a JSON list")

    items = [x for x in data if valid(x)]

    if len(items) < n:
        raise ValueError(
            f"Only {len(items)} valid stories returned; expected {n}"
        )

    return items[:n]
