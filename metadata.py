"""Generate title, description, tags and category for YouTube Shorts."""

import random

# Tags you specifically requested + a few strong ones for this style of content
BASE_TAGS = [
    "shorts",
    "mathexam",
    "dance",
    "english",
    "mathquiz",
    "englishlearning",
    "biology",
    "generalknowledgequiz",
    "quiz",
    "anatomy",
    "bodyfacts",
    "learnontiktok",
    "educational",
    "trivia",
    "knowledge",
]

def make_metadata(item, rng):
    """Return (title, description, tags, category_id)"""

    if item["type"] == "quiz":
        # Clean quiz-style titles
        templates = [
            f"Can You Answer This? {item['q']}",
            f"Quick Quiz: {item['q']}",
            f"Do You Know? {item['q']}",
            f"Test Yourself: {item['q']}",
            f"Anatomy Quiz – {item['q']}",
        ]
        title = rng.choice(templates)

        # Keep title under ~70 characters for better mobile display
        if len(title) > 70:
            title = f"Quick Quiz: {item['q']}"

        desc = (
            f"{item['q']}\n\n"
            f"Options: {', '.join(item['options'])}\n\n"
            f"Watch till the end for the answer!\n\n"
            f"#shorts #mathexam #dance #english #mathquiz #englishlearning "
            f"#biology #generalknowledgequiz #quiz #anatomy #bodyfacts"
        )

    else:
        # Fact style
        title = item["hook"]
        if len(title) > 70:
            title = title[:67] + "..."

        desc = (
            f"{item['hook']}\n\n"
            + "\n".join(item.get("lines", []))
            + "\n\n"
            f"#shorts #mathexam #dance #english #mathquiz #englishlearning "
            f"#biology #generalknowledgequiz #facts #didyouknow #knowledge"
        )

    # Always include the required tags + a few random extra ones
    tags = BASE_TAGS.copy()
    extra = ["science", "learning", "education", "brainteaser", "testyourknowledge", "viral"]
    rng.shuffle(extra)
    tags.extend(extra[:4])

    # Remove duplicates while preserving order
    seen = set()
    tags = [t for t in tags if not (t in seen or seen.add(t))]

    # YouTube category: 27 = Education
    category = "27"

    return title, desc, tags, category
