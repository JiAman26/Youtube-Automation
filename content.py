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

QUIZZES = [
    {"q": "Which animal has three hearts?", "options": ["Octopus", "Dolphin", "Penguin"], "answer": 0, "explain": "An octopus has two hearts for its gills and one for its body."},
    {"q": "Which planet has a day longer than its year?", "options": ["Mars", "Venus", "Jupiter"], "answer": 1, "explain": "Venus rotates so slowly that its day is longer than its year."},
    {"q": "Which one is a berry in botanical science?", "options": ["Strawberry", "Banana", "Raspberry"], "answer": 1, "explain": "A banana fits the botanical definition of a berry."},
    {"q": "What is the largest desert on Earth?", "options": ["Sahara", "Gobi", "Antarctica"], "answer": 2, "explain": "Antarctica is a desert because it receives very little precipitation."},
    {"q": "What is a baby frog called?", "options": ["Tadpole", "Cub", "Chick"], "answer": 0, "explain": "A young frog begins life as a tadpole."},
    {"q": "Which animal can change its colour?", "options": ["Chameleon", "Elephant", "Horse"], "answer": 0, "explain": "Chameleons can change colour for communication and other reasons."},
    {"q": "Which is the closest star to Earth?", "options": ["Sirius", "The Sun", "Polaris"], "answer": 1, "explain": "Our Sun is the closest star to Earth."},
    {"q": "How many sides does a hexagon have?", "options": ["Five", "Six", "Eight"], "answer": 1, "explain": "A hexagon has six sides."},
    {"q": "Which bird is famous for copying sounds?", "options": ["Parrot", "Ostrich", "Penguin"], "answer": 0, "explain": "Many parrot species can imitate sounds, including human speech."},
    {"q": "What do bees collect from flowers?", "options": ["Plastic", "Nectar and pollen", "Sand"], "answer": 1, "explain": "Bees collect nectar and pollen from flowers."},
    {"q": "Which ocean is the largest?", "options": ["Indian", "Atlantic", "Pacific"], "answer": 2, "explain": "The Pacific Ocean is the largest on Earth."},
    {"q": "What is the shape of a stop sign?", "options": ["Triangle", "Octagon", "Circle"], "answer": 1, "explain": "A standard stop sign has eight sides."},
    {"q": "Which animal is known as the tallest?", "options": ["Elephant", "Giraffe", "Camel"], "answer": 1, "explain": "The giraffe is the tallest living land animal."},
    {"q": "What is frozen water called?", "options": ["Steam", "Ice", "Mist"], "answer": 1, "explain": "When water freezes, it becomes ice."},
    {"q": "Which instrument has black and white keys?", "options": ["Piano", "Drum", "Flute"], "answer": 0, "explain": "A piano is played using a keyboard of black and white keys."},
    {"q": "Which animal is known for building dams?", "options": ["Beaver", "Tiger", "Zebra"], "answer": 0, "explain": "Beavers build dams using branches, mud and other materials."},
    {"q": "How many colours are traditionally named in a rainbow?", "options": ["Five", "Seven", "Ten"], "answer": 1, "explain": "The traditional list names seven colours."},
    {"q": "Which planet is known as the Red Planet?", "options": ["Mars", "Neptune", "Saturn"], "answer": 0, "explain": "Iron-rich dust gives Mars its reddish appearance."},
    {"q": "What is the largest land animal?", "options": ["Rhino", "African elephant", "Giraffe"], "answer": 1, "explain": "The African elephant is the largest living land animal."},
    {"q": "Which shape has no corners?", "options": ["Square", "Triangle", "Circle"], "answer": 2, "explain": "A circle has no corners or straight sides."},
]

PALETTES = [
    ((20, 20, 55), (95, 45, 160)),
    ((10, 30, 45), (0, 125, 135)),
    ((45, 10, 35), (165, 50, 95)),
    ((15, 15, 25), (60, 70, 120)),
]
ACCENTS = [(255, 221, 70), (90, 235, 255), (255, 120, 170), (140, 255, 160)]

ICONS = ("server", "firewall", "router", "network", "iot", "cpu", "cloud", "shield", "globe", "planet", "bulb")
ICON_WORDS = [
    ("octopus", "bulb"), ("shark", "bulb"), ("animal", "bulb"),
    ("planet", "planet"), ("venus", "planet"), ("moon", "planet"),
    ("sun", "planet"), ("space", "planet"), ("ocean", "globe"),
    ("internet", "globe"), ("computer", "cpu"), ("brain", "cpu"),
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
