"""Short-form, broad-audience content for YouTube Shorts.

Designed for simple, curiosity-led videos that viewers of different ages can
understand. Keeps the public interface used by the existing video builder:
FACTS, QUIZZES, PALETTES, ACCENTS, build_plan(), key(), icon_for(), segments_for().
"""

import random
import re

FACTS = [
    {"hook": "A day on Venus is longer than a year!", "lines": [
        "Venus spins so slowly that one day there lasts longer than its trip around the Sun.",
        "Imagine celebrating a birthday before your planet finishes one day!"
    ]},
    {"hook": "Octopuses have three hearts!", "lines": [
        "Two hearts send blood to the gills. The third sends blood around the body.",
        "And their blood is blue. Would you want one as a pet?"
    ]},
    {"hook": "A banana is technically a berry!", "lines": [
        "In botany, bananas fit the definition of a berry.",
        "But strawberries do not. Nature loves confusing us!"
    ]},
    {"hook": "Sharks are older than trees!", "lines": [
        "Sharks were swimming in Earth's oceans before the first trees appeared.",
        "So sharks are much older than the forests we see today."
    ]},
    {"hook": "Wombats make cube-shaped poop!", "lines": [
        "Yes, really. Wombats produce droppings shaped like little cubes.",
        "The shape helps them stay in place when wombats mark their territory."
    ]},
    {"hook": "The Eiffel Tower changes height!", "lines": [
        "When the weather gets hot, the metal expands.",
        "That can make the tower grow by several centimetres. Buildings can move!"
    ]},
    {"hook": "The Moon is slowly moving away!", "lines": [
        "The Moon moves away from Earth by about 3.8 centimetres each year.",
        "That is roughly the speed your fingernails grow!"
    ]},
    {"hook": "Honey can last for thousands of years!", "lines": [
        "Honey has very little water and is naturally acidic.",
        "When stored properly, it can stay edible for an incredibly long time."
    ]},
    {"hook": "Your nose can remember thousands of smells!", "lines": [
        "Smells are strongly connected to memory and emotion.",
        "One familiar smell can suddenly remind you of a place from childhood."
    ]},
    {"hook": "A group of flamingos is called a flamboyance!", "lines": [
        "That is the wonderfully colourful name for a group of flamingos.",
        "Honestly, could they have a more perfect group name?"
    ]},
    {"hook": "The Sun is not actually yellow!", "lines": [
        "Sunlight contains all the colours of the visible spectrum.",
        "From space, the Sun appears white. Earth's atmosphere changes how we see it."
    ]},
    {"hook": "There are more possible chess games than atoms!", "lines": [
        "The number of possible chess games is unbelievably huge.",
        "It is far beyond the number of atoms in the observable universe."
    ]},
    {"hook": "A cloud can weigh hundreds of tonnes!", "lines": [
        "A large cloud contains millions of tiny water droplets.",
        "They are spread across such a huge space that the cloud can float."
    ]},
    {"hook": "Butterflies taste with their feet!", "lines": [
        "Special sensors on their feet help them identify plants.",
        "It helps them find the right leaves for laying eggs."
    ]},
    {"hook": "The world's largest desert is icy!", "lines": [
        "Antarctica is the largest desert on Earth.",
        "A desert is defined by very little precipitation, not by being hot."
    ]},
    {"hook": "You can see a rainbow from a different angle!", "lines": [
        "A rainbow depends on where the Sun, water droplets and your eyes are.",
        "That is why two people standing apart may not see exactly the same rainbow."
    ]},
    {"hook": "Some turtles can breathe through their bottoms!", "lines": [
        "A few turtle species can absorb oxygen through tissues near the tail.",
        "It is a special adaptation, not something all turtles do."
    ]},
    {"hook": "The shortest war lasted less than an hour!", "lines": [
        "The Anglo-Zanzibar War of 1896 is often described as the shortest recorded war.",
        "History can be stranger than fiction."
    ]},
    {"hook": "Your brain is always working!", "lines": [
        "Even while you sleep, your brain helps control your body and process memories.",
        "So your brain never really clocks out."
    ]},
    {"hook": "A jellyfish has no brain!", "lines": [
        "Jellyfish use a simple nerve net to sense and respond to their surroundings.",
        "They can move and react without a central brain like ours."
    ]},
]

# Clean anatomy-style quizzes matching your reference video
QUIZZES = [
    {"q": "What is the main function of the heart?", "options": ["Clean", "Pump", "Store"], "answer": 1, "explain": "The heart pumps blood throughout the body."},
    {"q": "What is the main function of the brain?", "options": ["Control", "Digest", "Store"], "answer": 0, "explain": "The brain controls thoughts, movement, and body functions."},
    {"q": "What is the main function of the kidneys?", "options": ["Breathe", "Move", "Filter"], "answer": 2, "explain": "The kidneys filter waste and extra fluid from the blood."},
    {"q": "What is the main function of the lungs?", "options": ["Digest", "Breathe", "Repair"], "answer": 1, "explain": "The lungs take in oxygen and remove carbon dioxide."},
    {"q": "What is the main function of the stomach?", "options": ["Digest", "See", "Hear"], "answer": 0, "explain": "The stomach breaks down food during digestion."},
    {"q": "What is the main function of the skin?", "options": ["Make", "Pump", "Protect"], "answer": 2, "explain": "The skin protects the body from injury, germs, and the outside world."},
    {"q": "What is the main function of the eyes?", "options": ["Smell", "See", "Pump"], "answer": 1, "explain": "The eyes allow us to see the world around us."},
    {"q": "What is the main function of the liver?", "options": ["Filter blood", "Pump blood", "Store oxygen"], "answer": 0, "explain": "The liver filters toxins and helps process nutrients."},
    {"q": "What is the main function of the bones?", "options": ["Support", "Digest", "Breathe"], "answer": 0, "explain": "Bones support the body and protect important organs."},
    {"q": "What is the main function of the muscles?", "options": ["Move the body", "Filter blood", "Store fat"], "answer": 0, "explain": "Muscles allow us to move and keep our body stable."},
    {"q": "What is the main function of the ears?", "options": ["Hear", "See", "Smell"], "answer": 0, "explain": "The ears detect sound and help with balance."},
    {"q": "What is the main function of the nose?", "options": ["Smell", "Hear", "Taste"], "answer": 0, "explain": "The nose detects smells and helps filter the air we breathe."},
    {"q": "What is the main function of the tongue?", "options": ["Taste", "See", "Hear"], "answer": 0, "explain": "The tongue helps us taste food and also aids in speaking."},
    {"q": "What is the main function of the small intestine?", "options": ["Absorb nutrients", "Pump blood", "Store air"], "answer": 0, "explain": "The small intestine absorbs most of the nutrients from food."},
    {"q": "What is the main function of the large intestine?", "options": ["Absorb water", "Pump blood", "Filter air"], "answer": 0, "explain": "The large intestine absorbs water and forms waste."},
    {"q": "What is the main function of the bladder?", "options": ["Store urine", "Pump blood", "Digest food"], "answer": 0, "explain": "The bladder stores urine until it is ready to leave the body."},
    {"q": "What is the main function of the pancreas?", "options": ["Make insulin", "Pump blood", "Store oxygen"], "answer": 0, "explain": "The pancreas helps control blood sugar by making insulin."},
    {"q": "What is the main function of the gallbladder?", "options": ["Store bile", "Pump blood", "Filter air"], "answer": 0, "explain": "The gallbladder stores bile that helps digest fats."},
    {"q": "What is the main function of red blood cells?", "options": ["Carry oxygen", "Fight germs", "Clot blood"], "answer": 0, "explain": "Red blood cells carry oxygen from the lungs to the rest of the body."},
    {"q": "What is the main function of white blood cells?", "options": ["Fight infection", "Carry oxygen", "Store fat"], "answer": 0, "explain": "White blood cells help the body fight infection and disease."},
]

PALETTES = [
    ((245, 247, 250), (230, 235, 245)),   # clean light
    ((250, 250, 255), (235, 240, 250)),   # soft white-blue
    ((255, 250, 245), (245, 240, 235)),   # warm light
    ((240, 245, 250), (225, 235, 245)),   # cool light
]
ACCENTS = [(220, 50, 50), (30, 120, 220), (40, 160, 90), (180, 80, 40)]  # strong reds/blues for markers

ICONS = ("server", "firewall", "router", "network", "iot", "cpu", "cloud", "shield", "globe", "planet", "bulb")
ICON_WORDS = [
    ("octopus", "bulb"), ("shark", "bulb"), ("animal", "bulb"),
    ("planet", "planet"), ("venus", "planet"), ("moon", "planet"),
    ("sun", "planet"), ("space", "planet"), ("ocean", "globe"),
    ("internet", "globe"), ("computer", "cpu"), ("brain", "cpu"),
    ("heart", "bulb"), ("kidney", "bulb"), ("lung", "bulb"), ("stomach", "bulb"),
    ("skin", "bulb"), ("eye", "bulb"), ("liver", "bulb"), ("bone", "bulb"),
]


def build_plan():
    """Return a shuffled mix of facts and quizzes."""
    facts = FACTS[:]
    quizzes = QUIZZES[:]
    random.shuffle(facts)
    random.shuffle(quizzes)
    plan = []
    for i in range(max(len(facts), len(quizzes))):
        if i < len(facts):
            plan.append({"type": "fact", **facts[i]})
        if i < len(quizzes):
            plan.append({"type": "quiz", **quizzes[i]})
    return plan


def key(item):
    return item["hook"] if item["type"] == "fact" else item["q"]


def icon_for(item):
    """Choose a simple visual icon category for the item."""
    if item.get("icon") in ICONS:
        return item["icon"]
    text = " ".join([item.get("hook", ""), item.get("q", "")] + item.get("lines", [])).lower()
    words = set(re.findall(r"[a-z0-9-]+", text))
    for word, icon in ICON_WORDS:
        if word in words:
            return icon
    return "bulb"


def _segments_for(item, rng):
    """Return (segments, palette_index); preserve the video builder's fields."""
    palette = rng.randrange(len(PALETTES))
    if item["type"] == "fact":
        lines = item["lines"]
        segments = [
            {"text": item["hook"].upper(), "say": item["hook"], "min": 2.0, "style": "hook"},
        ]
        for line in lines:
            segments.append({"text": line, "say": line, "min": 3.0, "style": "body"})
        segments.append({
            "text": "WHAT DO YOU THINK?",
            "say": "What do you think? Tell us in the comments.",
            "min": 1.8,
            "style": "cta",
        })
        return segments, palette

    options = list(enumerate(item["options"]))
    rng.shuffle(options)
    letters = "ABC"[:len(options)]
    correct = next(i for i, (original_index, _) in enumerate(options) if original_index == item["answer"])
    option_text = "\n".join(f"{letters[i]}. {option}" for i, (_, option) in enumerate(options))
    option_say = " ".join(f"{letters[i]}. {option}." for i, (_, option) in enumerate(options))
    answer = options[correct][1]

    segments = [
        {"text": item["q"], "say": item["q"], "min": 2.5, "style": "hook"},
        {"text": option_text, "say": option_say, "min": 4.0, "style": "body"},
        {"text": "3", "say": None, "min": 0.7, "style": "count"},
        {"text": "2", "say": None, "min": 0.7, "style": "count"},
        {"text": "1", "say": None, "min": 0.7, "style": "count"},
        {
            "text": f"ANSWER: {letters[correct]}\n{answer}",
            "say": f"The answer is {letters[correct]}, {answer}. {item['explain']}",
            "min": 3.5,
            "style": "answer",
        },
        {
            "text": "DID YOU GET IT RIGHT?",
            "say": "Did you get it right? Comment your score.",
            "min": 1.8,
            "style": "cta",
        },
    ]
    return segments, palette


def segments_for(item, rng):
    """Add labels and icon metadata expected by the existing renderer."""
    segments, palette = _segments_for(item, rng)
    for segment in segments:
        segment["badge"] = "DID YOU KNOW" if item["type"] == "fact" else "QUICK QUIZ"
        segment["icon"] = icon_for(item)
    return segments, palette
