
"""YouTube metadata for comedy Shorts."""


def make_metadata(item, rng):

    hook = item.get(
        "hook",
        "Funny Cartoon Story"
    ).strip()

    title = f"{hook} 😂 #shorts"

    if len(title) > 100:
        title = title[:90].rstrip() + " #shorts"

    category = item.get(
        "category",
        "comedy"
    ).replace("_", " ")

    desc = (
        f"{hook}\n\n"
        f"A short original {category} story with a funny twist.\n"
        "Subscribe for more original cartoon comedy "
        "and entertaining stories.\n\n"
        "#shorts #comedy #funny #cartoon #humor"
    )

    tags = [
        "comedy",
        "funny",
        "cartoon",
        "animated story",
        "short comedy",
        "humor",
        "entertainment",
        "shorts"
    ]

    return title, desc, tags
