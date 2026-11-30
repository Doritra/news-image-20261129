"""Render the 29 November 2026 world-news front page to entry.png.

One 1024x1024 image holding 40 stories reported on Sunday 29 November
2026, grouped by region and field, with the three biggest stories
leading the page. Every glyph is drawn programmatically with Pillow
from the story lists below, so no lettering can come out garbled.

The render is deterministic: a fixed palette, fixed fonts, no clock,
no randomness, no network. Running it twice writes identical bytes.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 248, 241)
INK = (13, 16, 22)
BODY = (34, 37, 44)
MUTED = (92, 96, 104)
RULE = (196, 188, 168)
NAVY = (16, 32, 56)
RED = (168, 32, 36)
TEAL = (14, 102, 96)
GOLD = (176, 124, 22)
LEAD_BG = (232, 226, 208)
GOLD_TEXT = (214, 186, 120)

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"

ITEM_SIZE = 19
ITEM_STEP = 23


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    """Greedy word wrap measured with the real font; returns lines."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) > width and current:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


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

# (column, heading, colour, items) — left column first, then right.
SECTIONS = [
    ("L", "EUROPE & UKRAINE", RED, [
        "Zelenskyy warns of new strikes on power grid",
        "France slips into recession; S&P cuts outlook",
        "Thousands rally in Tbilisi for Europe",
        "Student protests in Tirana turn violent",
        "Switzerland eases arms export ban",
        "Europe to vote on first human spaceflight plan",
        "Crete: 1,000 migrants rescued in influx",
    ]),
    ("L", "ASIA-PACIFIC", TEAL, [
        "Taiwan votes to end nuclear-free policy",
        "Duterte's ICC trial opens on Monday",
        "Myanmar strikes kill nearly 50 in 3 days",
        "Kamchatka hit by magnitude 6.7 quake",
        "China: reunification 'cannot be stopped'",
        "PNG nears vote on Bougainville's future",
    ]),
    ("L", "AMERICAS", NAVY, [
        "Ecuador flood toll reaches 34 since August",
        "US forces down six drones over UK airbase",
        "Sheinbaum: DEA tip lines are 'meddling'",
        "Amazon workers strike in 20 countries",
        "Indiana bank shut down by regulators",
    ]),
    ("R", "MIDDLE EAST", GOLD, [
        "Iran says two tankers hit mines in Hormuz",
        "Israel approves pilot Gaza stabilisation force",
        "Eisenkot ends unity talks with Netanyahu",
        "Eight states urge Palestinian elections",
        "Gaza strikes kill eight despite ceasefire",
        "Iraq jails seven French IS members for life",
    ]),
    ("R", "AFRICA", RED, [
        "Uganda starts first African mRNA Ebola trial",
        "Sudan army seizes Samsour in Blue Nile",
        "Drone attacks kill 14 in West Kordofan",
        "Niger sanctions CNPC over Agadem field",
    ]),
    ("R", "TECHNOLOGY & CYBER", TEAL, [
        "SpaceX denies Iran used Starlink vs US forces",
        "Ukraine fields first AI ground robot in war",
        "US builds only 10% of power lines needed",
    ]),
    ("R", "SCIENCE & HEALTH", GOLD, [
        "Measles deaths hit historic low, WHO says",
        "UN warns hunger worsening in 16 hotspots",
        "COP31 ends with no fossil fuels in text",
    ]),
    ("R", "SPORT", RED, [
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


def draw_section(draw, x, y, width, title, colour, items):
    """One headed block of one-line stories; returns the y below it."""
    draw.rectangle([x, y, x + width, y + 28], fill=colour)
    draw.text((x + 10, y + 5), title, font=load(SANS_B, 18),
              fill=(255, 255, 255))
    y += 34
    bullet = load(SANS_B, ITEM_SIZE)
    text_font = load(SANS, ITEM_SIZE)
    for item in items:
        if draw.textlength(item, font=text_font) > width - 26:
            raise SystemExit("item too wide for its column: %r" % item)
        draw.text((x + 4, y), "\u2022", font=bullet, fill=colour)
        draw.text((x + 22, y), item, font=text_font, fill=INK)
        y += ITEM_STEP
    return y + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead: nameplate, the day in full, story count, date block.
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.text((36, 14), "THE WORLD IN ONE DAY", font=load(SANS_B, 21),
              fill=GOLD_TEXT)
    draw.text((36, 40), "Sunday 29 November 2026", font=load(SERIF_B, 46),
              fill=(255, 255, 255))
    draw.text((36, 94), "40 stories  \u00b7  every region  \u00b7  one page",
              font=load(SANS, 16), fill=(196, 208, 224))
    draw.text((812, 48), "29 NOV", font=load(SERIF_B, 34),
              fill=(255, 255, 255))
    draw.text((812, 86), "2026", font=load(SANS_B, 18), fill=GOLD_TEXT)

    # Lead band: three leads, the first one set larger and in red.
    y = 130
    draw.rectangle([24, y, W - 24, y + 160], fill=LEAD_BG)
    col_w, gap = 312, 12
    for i, (head, body) in enumerate(LEADS):
        x = 40 + i * (col_w + gap)
        head_size = 23 if i == 0 else 20
        # Never let a headline run into the next column: shrink it
        # until it fits its own column, then draw it.
        while (draw.textlength(head, font=load(SANS_B, head_size)) > col_w - 6
               and head_size > 14):
            head_size -= 1
        draw.text((x, y + 12), head, font=load(SANS_B, head_size),
                  fill=RED if i == 0 else INK)
        body_size = 16 if i == 0 else 15
        body_step = 21 if i == 0 else 20
        lines = wrap(draw, body, load(SANS, body_size), col_w - 6)
        by = y + 46
        for line in lines[:5]:
            draw.text((x, by), line, font=load(SANS, body_size), fill=BODY)
            by += body_step
    y += 172

    # Two-column sections, left and right tracked separately.
    cursors = {"L": y, "R": y}
    widths = {"L": 484, "R": 476}
    xs = {"L": 24, "R": 524}
    for side, title, colour, items in SECTIONS:
        cursors[side] = draw_section(draw, xs[side], cursors[side],
                                     widths[side], title, colour, items)

    # The day in numbers.
    ny = max(cursors.values()) + 2
    if ny + 58 > H - 22:
        raise SystemExit("sections overflow the page: numbers at %d" % ny)
    draw.rectangle([24, ny, W - 24, ny + 58], outline=RULE, width=2)
    draw.text((40, ny + 4), "THE DAY IN NUMBERS", font=load(SANS_B, 13),
              fill=NAVY)
    nx = 40
    for value, label in NUMBERS:
        draw.text((nx, ny + 20), value, font=load(SERIF_B, 20), fill=RED)
        draw.text((nx, ny + 43), label, font=load(SANS, 9), fill=MUTED)
        nx += 192

    draw.text((24, H - 18),
              "Sources: AP, Reuters, AFP, Al Jazeera, The Guardian and "
              "national reports of 29 Nov 2026.",
              font=load(SANS, 11), fill=MUTED)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
