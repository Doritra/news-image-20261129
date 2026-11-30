"""Sunday 29 November 2026, one page: 40 stories drawn with Pillow.

The picture is rendered from the STORIES tables below: three leads
across the top, then eight headed sections in two columns, then a
numbers strip. All lettering is drawn by the program, so nothing
can come out garbled, and the render is fully deterministic --
same palette, same fonts, no clock, no randomness, no network --
so two runs write identical bytes.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
PAL = {
    "paper": (250, 248, 241),
    "ink": (13, 16, 22),
    "body": (34, 37, 44),
    "muted": (92, 96, 104),
    "rule": (196, 188, 168),
    "navy": (16, 32, 56),
    "red": (168, 32, 36),
    "teal": (14, 102, 96),
    "gold": (176, 124, 22),
    "lead": (232, 226, 208),
    "goldtext": (214, 186, 120),
}
FONT_DIR = "/usr/share/fonts/truetype/liberation/"
FONT_FILES = {
    "sans": "LiberationSans-Regular.ttf",
    "sans_b": "LiberationSans-Bold.ttf",
    "serif_b": "LiberationSerif-Bold.ttf",
}
_cache = {}


def f(kind, size):
    """The Liberation font of a kind at a size, cached."""
    key = (kind, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FONT_DIR + FONT_FILES[kind], size)
    return _cache[key]


def split_lines(d, text, font, max_w):
    """Break text into lines that fit max_w, measured with font."""
    words = text.split()
    out, cur = [], ""
    for w in words:
        nxt = w if not cur else cur + " " + w
        if not cur or d.textlength(nxt, font=font) <= max_w:
            cur = nxt
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


LEADS = [
    ("SPAIN SWINGS RIGHT",
     "The People's Party and far-right Vox win a majority in "
     "Sunday's snap election; Pedro Sánchez concedes after "
     "eight years as prime minister."),
    ("PAKISTAN SENDS TROOPS",
     "Islamabad sends troops to defend Saudi Arabia as Houthi "
     "attacks on Jeddah and gas sites are claimed, the first "
     "move under August's trilateral pact."),
    ("DRONE WAR, SECOND NIGHT",
     "Russia says it downed 1,017 Ukrainian drones overnight; "
     "strikes kill at least four in all, and Ukraine hits a "
     "chemical plant deep inside Russia."),
]

# (side, heading, palette key, stories) — left column first.
SECTIONS = [
    ("L", "EUROPE & UKRAINE", "red", [
        "Zelenskyy warns of new strikes on power grid",
        "France slips into recession; S&P cuts outlook",
        "Thousands rally in Tbilisi for Europe",
        "Student protests in Tirana turn violent",
        "Switzerland eases arms export ban",
        "Europe to vote on first human spaceflight plan",
        "Crete: 1,000 migrants rescued in influx",
    ]),
    ("L", "ASIA-PACIFIC", "teal", [
        "Taiwan votes to end nuclear-free policy",
        "Duterte's ICC trial opens on Monday",
        "Myanmar strikes kill nearly 50 in 3 days",
        "Kamchatka hit by magnitude 6.7 quake",
        "China: reunification 'cannot be stopped'",
        "PNG nears vote on Bougainville's future",
    ]),
    ("L", "AMERICAS", "navy", [
        "Ecuador flood toll reaches 34 since August",
        "US forces down six drones over UK airbase",
        "Sheinbaum: DEA tip lines are 'meddling'",
        "Amazon workers strike in 20 countries",
        "Indiana bank shut down by regulators",
    ]),
    ("R", "MIDDLE EAST", "gold", [
        "Iran says two tankers hit mines in Hormuz",
        "Israel approves pilot Gaza stabilisation force",
        "Eisenkot ends unity talks with Netanyahu",
        "Eight states urge Palestinian elections",
        "Gaza strikes kill eight despite ceasefire",
        "Iraq jails seven French IS members for life",
    ]),
    ("R", "AFRICA", "red", [
        "Uganda starts first African mRNA Ebola trial",
        "Sudan army seizes Samsour in Blue Nile",
        "Drone attacks kill 14 in West Kordofan",
        "Niger sanctions CNPC over Agadem field",
    ]),
    ("R", "TECHNOLOGY & CYBER", "teal", [
        "SpaceX denies Iran used Starlink vs US forces",
        "Ukraine fields first AI ground robot in war",
        "US builds only 10% of power lines needed",
    ]),
    ("R", "SCIENCE & HEALTH", "gold", [
        "Measles deaths hit historic low, WHO says",
        "UN warns hunger worsening in 16 hotspots",
        "COP31 ends with no fossil fuels in text",
    ]),
    ("R", "SPORT", "red", [
        "Arsenal 2-2 Man City; Gunners stay six clear",
        "Everton 1-1 Liverpool in Merseyside derby",
        "Bournemouth win 11th straight in all comps",
    ]),
]

NUMBERS = [
    ("1,017", "drones Russia says it downed"),
    ("34", "dead in Ecuador floods since Aug"),
    ("6.7", "Kamchatka quake magnitude"),
    ("3m", "rials per dollar, record low"),
    ("7,297", "S&P 500, up 1.6%"),
]


class Column:
    """A vertical stack of headed story blocks."""

    def __init__(self, d, x, width, top):
        self.d = d
        self.x = x
        self.width = width
        self.y = top

    def block(self, title, colour, items):
        d = self.d
        d.rectangle([self.x, self.y, self.x + self.width, self.y + 28],
                    fill=PAL[colour])
        d.text((self.x + 10, self.y + 5), title, font=f("sans_b", 18),
               fill=(255, 255, 255))
        self.y += 34
        for item in items:
            if d.textlength(item, font=f("sans", 19)) > self.width - 26:
                raise SystemExit("story too wide: %r" % item)
            d.text((self.x + 4, self.y), "\u2022", font=f("sans_b", 19),
                   fill=PAL[colour])
            d.text((self.x + 22, self.y), item, font=f("sans", 19),
                   fill=PAL["ink"])
            self.y += 23
        self.y += 4


def render():
    pg = Image.new("RGB", PAGE, PAL["paper"])
    d = ImageDraw.Draw(pg)

    # Masthead: nameplate, the day in full, story count, date block.
    d.rectangle([0, 0, PAGE[0], 118], fill=PAL["navy"])
    d.text((36, 14), "THE WORLD IN ONE DAY", font=f("sans_b", 21),
           fill=PAL["goldtext"])
    d.text((36, 40), "Sunday 29 November 2026", font=f("serif_b", 46),
           fill=(255, 255, 255))
    d.text((36, 94), "40 stories  \u00b7  every region  \u00b7  one page",
           font=f("sans", 16), fill=(196, 208, 224))
    d.text((812, 48), "29 NOV", font=f("serif_b", 34),
           fill=(255, 255, 255))
    d.text((812, 86), "2026", font=f("sans_b", 18), fill=PAL["goldtext"])

    # Lead band: three leads, the first one set larger and in red.
    top = 130
    d.rectangle([24, top, PAGE[0] - 24, top + 160], fill=PAL["lead"])
    for i, (head, body) in enumerate(LEADS):
        x = 40 + i * 324
        size = 23 if i == 0 else 20
        while size > 14 and d.textlength(head, font=f("sans_b", size)) > 306:
            size -= 1
        d.text((x, top + 12), head, font=f("sans_b", size),
               fill=PAL["red"] if i == 0 else PAL["ink"])
        bsize = 16 if i == 0 else 15
        bstep = 21 if i == 0 else 20
        by = top + 46
        for line in split_lines(d, body, f("sans", bsize), 306)[:5]:
            d.text((x, by), line, font=f("sans", bsize), fill=PAL["body"])
            by += bstep

    # Two-column sections, left and right tracked separately.
    left = Column(d, 24, 484, top + 172)
    right = Column(d, 524, 476, top + 172)
    for side, title, colour, items in SECTIONS:
        (left if side == "L" else right).block(title, colour, items)

    # The day in numbers.
    ny = max(left.y, right.y) + 2
    if ny + 58 > PAGE[1] - 22:
        raise SystemExit("page overflow: numbers at %d" % ny)
    d.rectangle([24, ny, PAGE[0] - 24, ny + 58], outline=PAL["rule"],
                width=2)
    d.text((40, ny + 4), "THE DAY IN NUMBERS", font=f("sans_b", 13),
           fill=PAL["navy"])
    nx = 40
    for value, label in NUMBERS:
        d.text((nx, ny + 20), value, font=f("serif_b", 20),
               fill=PAL["red"])
        d.text((nx, ny + 43), label, font=f("sans", 9), fill=PAL["muted"])
        nx += 192

    d.text((24, PAGE[1] - 18),
           "Sources: AP, Reuters, AFP, Al Jazeera, The Guardian and "
           "national reports of 29 Nov 2026.",
           font=f("sans", 11), fill=PAL["muted"])
    return pg


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "entry.png"
    render().save(out, format="PNG", optimize=True)
    print(out, out.stat().st_size, "bytes")
