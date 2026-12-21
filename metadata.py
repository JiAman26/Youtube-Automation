import random


def make_metadata(item, rng):
    if item["type"] == "fact":
        title = f"{item['hook']} #shorts"
        topic = item["hook"]
        tags = ["facts", "did you know", "fun facts", "learn something new", "interesting facts"]
        extra = "#facts #didyouknow #learnontiktok"
    else:
        title = f"Can you get this right? {item['q']} #shorts"
        topic = item["q"]
        tags = ["quiz", "trivia", "general knowledge", "test yourself", "brain teaser"]
        extra = "#quiz #trivia #generalknowledge"
    if len(title) > 100:
        title = title[:90].rstrip() + " #shorts"
    desc = (f"{topic}\n\nA quick 20 second {'fact' if item['type']=='fact' else 'quiz'} you can learn from. "
            "Follow @Trending for new ones every day!\n\n#shorts " + extra)
    tags += ["shorts", "education", "trending"]
    return title, desc, tags
