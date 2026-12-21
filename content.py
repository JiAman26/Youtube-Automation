"""Built-in content (all well-established facts). Turn on USE_AI=1 to get fresh items daily (see generate.py)."""
import random

FACTS = [
    {"hook": "Honey never spoils", "lines": ["Jars of honey found in ancient Egyptian tombs were thousands of years old and still looked edible.", "Honey has very little water and is slightly acidic, so bacteria can't grow in it."]},
    {"hook": "Octopuses have 3 hearts", "lines": ["Two hearts pump blood through the gills. The third pumps it to the rest of the body.", "Their blood is blue because it uses copper to carry oxygen."]},
    {"hook": "Bananas are berries", "lines": ["Botanically, a berry grows from a single flower and has seeds inside the flesh. Bananas fit that.", "Strawberries don't. They are not true berries."]},
    {"hook": "A day on Venus is longer than its year", "lines": ["Venus takes about 243 Earth days to spin once.", "But it circles the Sun in only about 225 Earth days."]},
    {"hook": "Your brain is an energy hog", "lines": ["It weighs about 2 percent of your body, yet uses roughly 20 percent of your energy."]},
    {"hook": "Sharks are older than trees", "lines": ["Sharks have swum the oceans for over 400 million years.", "The first trees appeared around 350 to 385 million years ago."]},
    {"hook": "Wombats poop cubes", "lines": ["Wombats are the only animals known to produce cube shaped droppings.", "They use them to mark territory, and the cubes don't roll away."]},
    {"hook": "Oxford is older than the Aztec Empire", "lines": ["Teaching at Oxford University began around 1096.", "The Aztec city of Tenochtitlan was founded in 1325."]},
    {"hook": "The rule of 72", "lines": ["Divide 72 by an interest rate to estimate how many years it takes money to double.", "At 8 percent, money doubles in about 9 years. This is general education, not financial advice."]},
    {"hook": "Teens need more sleep than you think", "lines": ["Health experts recommend 8 to 10 hours a night for ages 13 to 18.", "Adults generally need at least 7 hours."]},
    {"hook": "The Eiffel Tower grows in summer", "lines": ["Heat makes the iron expand, so the tower can grow taller by up to 15 centimeters."]},
    {"hook": "Stop cramming", "lines": ["Spaced repetition means reviewing material at increasing intervals.", "Research consistently shows it beats cramming for long term memory."]},
    {"hook": "Sunlight is 8 minutes old", "lines": ["Light from the Sun takes about 8 minutes and 20 seconds to reach Earth.", "So you always see the Sun as it was a few minutes ago."]},
    {"hook": "You lose bones as you grow", "lines": ["Babies are born with around 300 bones.", "Many fuse together, leaving adults with 206."]},
    {"hook": "A group of flamingos", "lines": ["It's called a flamboyance.", "And yes, that's the official term."]},
    {"hook": "Cleopatra and the Moon landing", "lines": ["Cleopatra lived about 2,000 years before the Moon landing.", "But the Great Pyramid was already about 2,500 years old when she was born."]},
    {"hook": "Try the Pomodoro method", "lines": ["Work with full focus for 25 minutes, then take a 5 minute break.", "After four rounds, take a longer break. It makes starting easier."]},
    {"hook": "Build an emergency fund", "lines": ["Many financial educators suggest saving 3 to 6 months of basic expenses.", "Start small. Even a little each week adds up. General education, not advice."]},
    {"hook": "Lightning is hotter than the Sun", "lines": ["A lightning bolt heats the air around it to about 30,000 degrees Celsius.", "That's roughly five times hotter than the surface of the Sun."]},
    {"hook": "Water can boil and freeze at once", "lines": ["At a special point called the triple point, water exists as ice, liquid and vapor together.", "It happens at a very low pressure and just above 0 degrees Celsius."]},
]

QUIZZES = [
    {"q": "What is the smallest country in the world?", "options": ["Vatican City", "Monaco", "Malta"], "answer": 0, "explain": "Vatican City covers less than half a square kilometer."},
    {"q": "How many hearts does an octopus have?", "options": ["2", "3", "4"], "answer": 1, "explain": "Two for the gills and one for the body."},
    {"q": "What is the hardest natural substance?", "options": ["Quartz", "Diamond", "Topaz"], "answer": 1, "explain": "Diamond is a 10 on the Mohs hardness scale."},
    {"q": "What is the chemical symbol for gold?", "options": ["Ag", "Au", "Gd"], "answer": 1, "explain": "Au comes from the Latin word aurum."},
    {"q": "Which is the largest ocean?", "options": ["Atlantic", "Indian", "Pacific"], "answer": 2, "explain": "The Pacific covers about a third of Earth's surface."},
    {"q": "Which gas do plants absorb from the air?", "options": ["Oxygen", "Carbon dioxide", "Nitrogen"], "answer": 1, "explain": "Plants use carbon dioxide for photosynthesis."},
    {"q": "Who painted the Mona Lisa?", "options": ["Michelangelo", "Leonardo da Vinci", "Raphael"], "answer": 1, "explain": "Leonardo painted it in the early 1500s."},
    {"q": "What is the capital of Australia?", "options": ["Sydney", "Melbourne", "Canberra"], "answer": 2, "explain": "Canberra was built as a compromise between Sydney and Melbourne."},
    {"q": "How many bones are in an adult human body?", "options": ["206", "300", "150"], "answer": 0, "explain": "Babies have more, but many bones fuse over time."},
    {"q": "What does HTTP stand for?", "options": ["Hypertext Transfer Protocol", "High Tech Transfer Process", "Home Tool Text Protocol"], "answer": 0, "explain": "It's the protocol your browser uses to load web pages."},
    {"q": "Which element has atomic number 1?", "options": ["Helium", "Hydrogen", "Oxygen"], "answer": 1, "explain": "Hydrogen is the lightest and most abundant element."},
    {"q": "In what year did humans first land on the Moon?", "options": ["1965", "1969", "1972"], "answer": 1, "explain": "Apollo 11 landed in July 1969."},
    {"q": "What is the rule of 72 used for?", "options": ["Estimating years to double money", "Calculating taxes", "Setting a budget"], "answer": 0, "explain": "Divide 72 by the interest rate."},
    {"q": "Which of these is a berry, botanically?", "options": ["Strawberry", "Banana", "Raspberry"], "answer": 1, "explain": "Bananas fit the botanical definition. Strawberries and raspberries don't."},
    {"q": "What is the fastest land animal?", "options": ["Cheetah", "Pronghorn", "Lion"], "answer": 0, "explain": "Cheetahs can reach about 100 kilometers per hour in short bursts."},
]

PALETTES = [((20, 20, 55), (95, 45, 160)), ((10, 30, 45), (0, 125, 135)),
            ((45, 10, 35), (165, 50, 95)), ((15, 15, 25), (60, 70, 120))]
ACCENTS = [(255, 221, 70), (90, 235, 255), (255, 120, 170), (140, 255, 160)]


def build_plan():
    plan, f, q = [], FACTS[:], QUIZZES[:]
    random.Random(7).shuffle(f)
    random.Random(8).shuffle(q)
    for i in range(max(len(f), len(q))):
        if i < len(f): plan.append({"type": "fact", **f[i]})
        if i < len(q): plan.append({"type": "quiz", **q[i]})
    return plan


def key(item):
    return item["hook"] if item["type"] == "fact" else item["q"]


def segments_for(item, rng):
    """Return (segments, palette_index). Each segment: text, say, min seconds, style."""
    pal = rng.randrange(len(PALETTES))
    if item["type"] == "fact":
        segs = [{"text": item["hook"].upper(), "say": item["hook"], "min": 2.5, "style": "hook"}]
        segs += [{"text": l, "say": l, "min": 2.5, "style": "body"} for l in item["lines"]]
        segs.append({"text": "FOLLOW FOR A\nNEW FACT DAILY", "say": "Follow for a new fact every day.", "min": 2.0, "style": "cta"})
        return segs, pal
    opts = list(enumerate(item["options"]))
    rng.shuffle(opts)
    letters = "ABC"[:len(opts)]
    correct = [i for i, (orig, _) in enumerate(opts) if orig == item["answer"]][0]
    opt_text = "\n".join(f"{letters[i]}.  {o}" for i, (_, o) in enumerate(opts))
    opt_say = " ".join(f"{letters[i]}, {o}." for i, (_, o) in enumerate(opts))
    ans = opts[correct][1]
    segs = [{"text": item["q"], "say": item["q"], "min": 3.0, "style": "hook"},
            {"text": opt_text, "say": opt_say, "min": 3.5, "style": "body"}]
    segs += [{"text": str(n), "say": None, "min": 1.0, "style": "count"} for n in (3, 2, 1)]
    segs.append({"text": f"ANSWER: {letters[correct]}\n{ans}", "say": f"The answer is {letters[correct]}, {ans}. {item['explain']}",
                 "min": 4.0, "style": "answer"})
    segs.append({"text": "FOLLOW FOR\nMORE QUIZZES", "say": "Follow for more quizzes.", "min": 1.8, "style": "cta"})
    return segs, pal
