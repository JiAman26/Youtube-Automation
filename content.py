
"""Built-in clean comedy stories and scene planning."""
import random

PALETTES = [
    ((20, 20, 55), (95, 45, 160)),
    ((10, 30, 45), (0, 125, 135)),
    ((45, 10, 35), (165, 50, 95)),
    ((15, 15, 25), (60, 70, 120))
]

ACCENTS = [
    (255, 221, 70),
    (90, 235, 255),
    (255, 120, 170),
    (140, 255, 160)
]

BUILTIN = [
    {
        "type": "comedy",
        "category": "animated_story",
        "hook": "The Robot Makes Breakfast",
        "character": "A small friendly blue household robot with a round head, glowing teal eyes, and a yellow scarf.",
        "beats": [
            "The robot promised to make the perfect breakfast for its owner.",
            "It proudly served a plate with one banana and a tiny instruction manual.",
            "The manual said: Step one, find breakfast. The robot had eaten the toast while testing it."
        ]
    },
    {
        "type": "comedy",
        "category": "funny_conversation",
        "hook": "The Smart Fridge Has Opinions",
        "character": "A cute silver smart refrigerator with expressive cartoon eyes on its screen and tiny wheels.",
        "beats": [
            "The fridge asked why someone kept opening its door.",
            "The human said they were looking for inspiration.",
            "The fridge replied: Try the vegetable drawer. Those carrots have been waiting for a big moment."
        ]
    },
    {
        "type": "comedy",
        "category": "unexpected_twist",
        "hook": "The Five Minute Workout",
        "character": "A cheerful round orange cartoon cat wearing a purple headband and tiny sneakers.",
        "beats": [
            "The cat announced a serious plan to exercise every morning.",
            "It placed its sneakers beside the bed and set three alarms.",
            "The next morning, the cat used the sneakers as pillows and called it resting between sets."
        ]
    },
    {
        "type": "comedy",
        "category": "narrated_comedy",
        "hook": "The Great Remote Mystery",
        "character": "A funny cartoon detective with curly hair, a green jacket, and an oversized magnifying glass.",
        "beats": [
            "The detective searched the whole living room for the missing TV remote.",
            "They checked under cushions, behind books, and inside the fridge.",
            "At last, the detective solved the mystery: the remote was in their other hand."
        ]
    },
    {
        "type": "comedy",
        "category": "animated_story",
        "hook": "The Superhero and the Cat",
        "character": "A tiny superhero with a red cape, oversized glasses, and bright yellow boots.",
        "beats": [
            "The superhero promised to save the city before lunchtime.",
            "A kitten was stuck on a very low tree branch.",
            "The hero flew up dramatically, then realized the kitten had climbed down by itself."
        ]
    },
    {
        "type": "comedy",
        "category": "funny_conversation",
        "hook": "The Alarm Clock Negotiation",
        "character": "A round pink alarm clock character with little arms, expressive eyes, and a blue nightcap.",
        "beats": [
            "The alarm clock shouted that it was time to wake up.",
            "The sleepy human asked for five more minutes.",
            "The clock replied: You have negotiated five more minutes fourteen times. I need a union."
        ]
    },
    {
        "type": "comedy",
        "category": "unexpected_twist",
        "hook": "The Perfect Memory Plan",
        "character": "A nervous cartoon squirrel wearing round glasses and carrying a notebook.",
        "beats": [
            "The squirrel wrote a list so it would never forget anything again.",
            "It carefully added every important task to the notebook.",
            "Then it forgot where it had put the notebook and wrote that down on a second list."
        ]
    },
    {
        "type": "comedy",
        "category": "narrated_comedy",
        "hook": "The World's Best Chef",
        "character": "A dramatic cartoon penguin chef wearing a tall white hat and red neckerchief.",
        "beats": [
            "The penguin chef announced a revolutionary new recipe.",
            "The audience gathered as the chef lifted a silver lid.",
            "Underneath was plain toast. The chef called it bread with a plot twist."
        ]
    },
    {
        "type": "comedy",
        "category": "funny_conversation",
        "hook": "The Wi-Fi Router's Advice",
        "character": "A friendly black Wi-Fi router with glowing antennae and expressive cartoon eyes.",
        "beats": [
            "The laptop complained that the internet had stopped working.",
            "The router said: Have you tried turning me off and on?",
            "The laptop replied: You give that advice every day. The router said: And yet here we are."
        ]
    },
    {
        "type": "comedy",
        "category": "unexpected_twist",
        "hook": "The Surprise Party",
        "character": "A cheerful cartoon dog wearing a party hat and carrying a colorful gift box.",
        "beats": [
            "Everyone hid behind the sofa to surprise the dog.",
            "The dog walked in and shouted: Surprise!",
            "It had organized its own party and everyone else was the surprise guest."
        ]
    }
]


def build_plan():
    return [dict(x) for x in BUILTIN]


def key(item):
    return str(item.get("hook", "")).strip().lower()


def scene_prompts(item):
    character = item.get(
        "character",
        "A friendly original cartoon character with a distinctive outfit."
    )

    beats = list(item.get("beats", []))

    while len(beats) < 3:
        beats.append("The character reacts in a funny way.")

    prompts = [
        f"Opening scene for a funny family-friendly 3D animated short: {character} introduces the story, expressive pose, colorful cozy setting, cinematic composition.",

        f"Middle scene for the same cartoon short: {character} {beats[1]}, lively physical comedy, clear facial expression, colorful environment.",

        f"Final punchline scene for the same cartoon short: {character} {beats[2]}, hilarious surprised reaction, playful visual gag, cinematic framing."
    ]

    return [
        p + " Vertical 9:16 composition, polished 3D animated movie look, no words, no letters, no captions, no logos, original character."
        for p in prompts
    ]


def segments_for(item, rng):
    pal = rng.randrange(len(PALETTES))

    beats = item.get("beats", [])[:3]

    while len(beats) < 3:
        beats.append("The character reacts in a funny way.")

    segments = [
        {
            "text": item["hook"],
            "say": item["hook"],
            "min": 2.4,
            "style": "hook",
            "scene_index": 0
        },
        {
            "text": beats[0],
            "say": beats[0],
            "min": 3.0,
            "style": "body",
            "scene_index": 0
        },
        {
            "text": beats[1],
            "say": beats[1],
            "min": 3.0,
            "style": "body",
            "scene_index": 1
        },
        {
            "text": beats[2],
            "say": beats[2],
            "min": 3.5,
            "style": "punchline",
            "scene_index": 2
        },
        {
            "text": "FOLLOW FOR MORE FUNNY STORIES",
            "say": "Follow for more funny stories.",
            "min": 1.8,
            "style": "cta",
            "scene_index": 2
        }
    ]

    return segments, pal
