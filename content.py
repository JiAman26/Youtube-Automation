"""Built-in content (all well-established facts). Turn on USE_AI=1 to get fresh items daily (see generate.py)."""
import random
import re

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


def _segments_for(item, rng):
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


TECH_FACTS = [
    {"cat": "tech", "hook": "The first computer bug was real", "lines": ["In 1947, engineers found a moth stuck inside a Harvard computer and taped it into their logbook.", "Engineers already used the word bug, but this became the famous example."]},
    {"cat": "tech", "hook": "The first website is still online", "lines": ["The first website went live in 1991 at CERN.", "A copy is still online at info dot cern dot ch."]},
    {"cat": "tech", "hook": "The internet's first message was LO", "lines": ["In 1969, researchers tried to send the word LOGIN over ARPANET, the ancestor of the internet.", "The system crashed after two letters, so the first message was just LO."]},
    {"cat": "tech", "hook": "Early hard drives weighed a ton", "lines": ["In 1956, IBM's first hard drive stored about 5 megabytes.", "It weighed over a ton. One phone photo is bigger than that today."]},
    {"cat": "tech", "hook": "Apollo's computer was tiny", "lines": ["The Apollo 11 guidance computer had only about 4 kilobytes of working memory.", "A single phone photo is hundreds of times bigger."]},
    {"cat": "tech", "hook": "Wi-Fi doesn't stand for anything", "lines": ["A branding company invented the name Wi-Fi.", "It was never short for wireless fidelity, even though many people think so."]},
    {"cat": "tech", "hook": "Google started as a typo", "lines": ["The name comes from googol, the number 1 followed by 100 zeros.", "It was spelled differently when the founders registered it."]},
    {"cat": "tech", "hook": "Python is named after comedy", "lines": ["The Python programming language is named after the comedy group Monty Python, not the snake."]},
    {"cat": "tech", "hook": "Your phone chip has billions of switches", "lines": ["Modern phone chips contain billions of tiny switches called transistors.", "Each one is far smaller than a virus."]},
    {"cat": "tech", "hook": "A stronger password trick", "lines": ["Four random words strung together are often stronger than a short complicated password, and easier to remember.", "Also turn on two step login wherever you can."]},
    {"cat": "tech", "hook": "The at sign in email", "lines": ["In 1971, engineer Ray Tomlinson picked the at symbol to separate a user name from a computer name.", "That is why every email address has one."]},
]

TECH_QUIZZES = [
    {"cat": "tech", "q": "What does CPU stand for?", "options": ["Central Processing Unit", "Computer Personal Unit", "Core Power Utility"], "answer": 0, "explain": "The CPU is the main brain of a computer."},
    {"cat": "tech", "q": "Who is often called the first computer programmer?", "options": ["Ada Lovelace", "Alan Turing", "Grace Hopper"], "answer": 0, "explain": "She wrote the first published algorithm for a machine in the 1840s."},
    {"cat": "tech", "q": "Which language is used to style web pages?", "options": ["Python", "CSS", "SQL"], "answer": 1, "explain": "CSS controls colors, fonts and layout."},
    {"cat": "tech", "q": "How many bits are in one byte?", "options": ["4", "8", "16"], "answer": 1, "explain": "One byte is 8 bits."},
    {"cat": "tech", "q": "What does GPS stand for?", "options": ["Global Positioning System", "General Pilot Signal", "Ground Path Satellite"], "answer": 0, "explain": "It uses satellites to work out where you are."},
    {"cat": "tech", "q": "What does USB stand for?", "options": ["Universal Serial Bus", "Unified System Board", "Universal Signal Booster"], "answer": 0, "explain": "It is a standard way to connect devices."},
    {"cat": "tech", "q": "Which company was founded by Bill Gates and Paul Allen?", "options": ["Apple", "Microsoft", "Intel"], "answer": 1, "explain": "They founded Microsoft in 1975."},
    {"cat": "tech", "q": "What is the cloud in cloud storage?", "options": ["Servers in data centers", "Real clouds", "Satellites only"], "answer": 0, "explain": "Your files live on someone else's computers, reached over the internet."},
    {"cat": "tech", "q": "What does Wi-Fi use to send data?", "options": ["Sound waves", "Radio waves", "Visible light only"], "answer": 1, "explain": "Wi-Fi sends data using radio waves."},
]

NET_FACTS = [
    {"cat": "tech", "icon": "firewall", "hook": "A firewall is named after a wall", "lines": ["In buildings, a firewall stops a fire from spreading.", "A computer firewall does a similar job: it blocks unwanted traffic from reaching your network."]},
    {"cat": "tech", "icon": "firewall", "hook": "Web traffic uses numbered doors", "lines": ["Computers use numbered ports. Plain web pages use port 80, and secure HTTPS pages use port 443.", "A firewall can open or close each port."]},
    {"cat": "tech", "icon": "router", "hook": "What a router really does", "lines": ["A router passes data between networks, like your home network and the internet.", "The box from your internet provider is usually a router and a Wi-Fi access point in one."]},
    {"cat": "tech", "icon": "router", "hook": "2.4 or 5 gigahertz Wi-Fi", "lines": ["2.4 gigahertz Wi-Fi usually reaches farther through walls.", "5 gigahertz is usually faster, but over shorter distances."]},
    {"cat": "tech", "icon": "network", "hook": "Your data travels in packets", "lines": ["Data on a network is cut into small packets.", "They can take different routes and are put back together at the destination."]},
    {"cat": "tech", "icon": "network", "hook": "IPv4 is running out of addresses", "lines": ["An IPv4 address has 32 bits, which allows about 4.3 billion addresses.", "That is why IPv6 was created, with far more."]},
    {"cat": "tech", "icon": "network", "hook": "Millions of homes share one address", "lines": ["Addresses starting with 192.168 are reserved for private networks.", "So millions of homes can use the same ones without clashing."]},
    {"cat": "tech", "icon": "network", "hook": "Every network card has a name tag", "lines": ["Each network card has a unique hardware address called a MAC address.", "It is made of six pairs of letters and numbers."]},
    {"cat": "tech", "icon": "network", "hook": "Why it's called ping", "lines": ["The ping tool is named after a sonar pulse.", "It sends a tiny message and measures how long the reply takes."]},
    {"cat": "tech", "icon": "globe", "hook": "DNS is the internet's phone book", "lines": ["Computers talk with numbers, but people remember names.", "DNS turns a name like example dot com into the number a computer needs."]},
    {"cat": "tech", "icon": "server", "hook": "A server is just a computer", "lines": ["A server is a computer set up to serve data to other devices.", "Websites, games and email all run on servers."]},
    {"cat": "tech", "icon": "server", "hook": "Why data centers need cooling", "lines": ["Servers give off a lot of heat.", "So data centers spend a large share of their energy on cooling."]},
    {"cat": "tech", "icon": "server", "hook": "What 99.9 percent uptime means", "lines": ["It sounds perfect, but it still allows about 8 and a half hours of downtime a year.", "Each extra nine cuts that time by ten."]},
    {"cat": "tech", "icon": "server", "hook": "Supercomputers all run Linux", "lines": ["Since 2017, all 500 of the world's fastest supercomputers have run Linux."]},
    {"cat": "tech", "icon": "cloud", "hook": "The cloud started in 2006", "lines": ["Amazon launched its S3 storage service in 2006, one of the first big public cloud services.", "The cloud is simply other people's servers that you rent."]},
    {"cat": "tech", "icon": "iot", "hook": "What is the Internet of Things", "lines": ["It means everyday objects like bulbs, watches and thermostats that connect to the internet.", "IoT for short."]},
    {"cat": "tech", "icon": "iot", "hook": "The first IoT device was a soda machine", "lines": ["In the early 1980s, students at Carnegie Mellon connected a soda machine to the internet's ancestor.", "They could check if drinks were cold before walking over."]},
    {"cat": "tech", "icon": "iot", "hook": "Change your smart device password", "lines": ["Many smart devices ship with a default password that attackers know.", "Changing it is one of the easiest ways to protect your network."]},
    {"cat": "tech", "icon": "iot", "hook": "Bluetooth is named after a king", "lines": ["It honors Harald Bluetooth, a Danish king who united tribes.", "The logo combines his initials in old Viking runes."]},
    {"cat": "tech", "icon": "shield", "hook": "The padlock does not mean safe", "lines": ["The padlock in your browser means the connection is encrypted.", "It does not mean the website is trustworthy. Scam sites can have it too."]},
    {"cat": "tech", "icon": "shield", "hook": "What a VPN really does", "lines": ["A VPN encrypts your connection to the VPN server.", "It does not make you anonymous and it does not stop malware."]},
    {"cat": "tech", "icon": "shield", "hook": "Two step login stops many break ins", "lines": ["Even if someone steals your password, they also need a second proof, like a code from your phone."]},
    {"cat": "tech", "icon": "shield", "hook": "How phishing works", "lines": ["Phishing messages pretend to be a trusted brand to trick you into typing your password.", "Always check the web address before you log in."]},
    {"cat": "tech", "icon": "network", "hook": "Ethernet is older than you think", "lines": ["Ethernet was invented at Xerox PARC in the 1970s.", "Cables with the same name still connect most offices today."]},
]

NET_QUIZZES = [
    {"cat": "tech", "icon": "firewall", "q": "What does a firewall do?", "options": ["Filters network traffic by rules", "Cools the server room", "Speeds up Wi-Fi"], "answer": 0, "explain": "It allows or blocks traffic based on security rules."},
    {"cat": "tech", "icon": "firewall", "q": "Which port does HTTPS normally use?", "options": ["80", "443", "21"], "answer": 1, "explain": "Port 443 is the standard for secure web traffic."},
    {"cat": "tech", "icon": "router", "q": "Which device passes data between networks?", "options": ["Monitor", "Router", "Keyboard"], "answer": 1, "explain": "A router connects networks, like your home and the internet."},
    {"cat": "tech", "icon": "router", "q": "Which Wi-Fi band usually reaches farther?", "options": ["2.4 gigahertz", "5 gigahertz", "6 gigahertz"], "answer": 0, "explain": "Lower frequencies pass through walls better."},
    {"cat": "tech", "icon": "network", "q": "What does IP stand for in IP address?", "options": ["Instant Packet", "Internet Protocol", "Internal Port"], "answer": 1, "explain": "An IP address identifies a device on a network."},
    {"cat": "tech", "icon": "network", "q": "How many bits are in an IPv4 address?", "options": ["16", "32", "64"], "answer": 1, "explain": "32 bits allow about 4.3 billion addresses."},
    {"cat": "tech", "icon": "network", "q": "What does LAN stand for?", "options": ["Large Access Node", "Linked Antenna Network", "Local Area Network"], "answer": 2, "explain": "A LAN connects devices in one place, like a home or office."},
    {"cat": "tech", "icon": "network", "q": "What does a network switch do?", "options": ["Blocks viruses", "Connects devices on the same network", "Plays music"], "answer": 1, "explain": "A switch passes data between devices in a local network."},
    {"cat": "tech", "icon": "globe", "q": "What does DNS do?", "options": ["Turns names into IP addresses", "Encrypts email", "Stores photos"], "answer": 0, "explain": "It is like the internet's phone book."},
    {"cat": "tech", "icon": "server", "q": "What is a server?", "options": ["A type of cable", "A computer that serves data to other devices", "A phone charger"], "answer": 1, "explain": "Websites, email and games all run on servers."},
    {"cat": "tech", "icon": "server", "q": "What does SSD stand for?", "options": ["Solid State Drive", "Super Speed Disk", "System Storage Device"], "answer": 0, "explain": "An SSD stores data on flash memory with no moving parts."},
    {"cat": "tech", "icon": "iot", "q": "What does IoT stand for?", "options": ["Input Output Tool", "Internal Office Terminal", "Internet of Things"], "answer": 2, "explain": "It means everyday objects connected to the internet."},
    {"cat": "tech", "icon": "iot", "q": "Which of these is an IoT device?", "options": ["Paper map", "Smart thermostat", "Mechanical clock"], "answer": 1, "explain": "A smart thermostat connects to the internet."},
    {"cat": "tech", "icon": "shield", "q": "What does VPN stand for?", "options": ["Virtual Private Network", "Very Protected Node", "Verified Public Network"], "answer": 0, "explain": "It encrypts your connection to a VPN server."},
    {"cat": "tech", "icon": "shield", "q": "What does two factor login add?", "options": ["A longer username", "A second proof of identity", "A faster connection"], "answer": 1, "explain": "Usually a code from your phone or an app."},
    {"cat": "tech", "icon": "shield", "q": "What is phishing?", "options": ["Tricking you into giving away private info", "Speeding up a network", "Fishing for cables"], "answer": 0, "explain": "Never type a password on a link you did not check."},
    {"cat": "tech", "icon": "cloud", "q": "In which year did Amazon launch its S3 cloud storage?", "options": ["1999", "2006", "2012"], "answer": 1, "explain": "S3 launched in 2006."},
]

FACTS += TECH_FACTS + NET_FACTS
QUIZZES += TECH_QUIZZES + NET_QUIZZES

ICONS = ("server", "firewall", "router", "network", "iot", "cpu", "cloud", "shield", "globe", "planet", "bulb")
# first match wins; whole words only
ICON_WORDS = [
    ("firewall", "firewall"), ("router", "router"), ("wi-fi", "router"), ("wifi", "router"),
    ("server", "server"), ("servers", "server"), ("data center", "server"),
    ("password", "shield"), ("security", "shield"), ("phishing", "shield"), ("vpn", "shield"),
    ("cloud", "cloud"), ("iot", "iot"), ("smart", "iot"),
    ("network", "network"), ("packet", "network"), ("ethernet", "network"), ("arpanet", "network"),
    ("internet", "globe"), ("website", "globe"), ("web", "globe"), ("dns", "globe"), ("http", "globe"),
    ("ocean", "globe"), ("country", "globe"), ("capital", "globe"),
    ("cpu", "cpu"), ("chip", "cpu"), ("transistors", "cpu"), ("computer", "cpu"),
    ("planet", "planet"), ("venus", "planet"), ("sun", "planet"), ("sunlight", "planet"),
    ("moon", "planet"), ("space", "planet"), ("apollo", "planet"),
]


def icon_for(item):
    """Which 3D icon to show: the item's own icon, else guessed from its words, else a chip or a bulb."""
    if item.get("icon") in ICONS:
        return item["icon"]
    text = " ".join([item.get("hook", ""), item.get("q", "")] + item.get("lines", [])).lower()
    words = set(re.findall(r"[a-z0-9-]+", text))
    for key, icon in ICON_WORDS:
        if key in words or (" " in key and key in text):
            return icon
    return "cpu" if item.get("cat") == "tech" else "bulb"


def segments_for(item, rng):
    segs, pal = _segments_for(item, rng)
    tech = item.get("cat") == "tech"
    badge = ("TECH FACT" if tech else "DID YOU KNOW") if item["type"] == "fact" else ("TECH QUIZ" if tech else "QUIZ")
    icon = icon_for(item)
    for sg in segs:
        sg["badge"] = badge
        sg["icon"] = icon
    return segs, pal
