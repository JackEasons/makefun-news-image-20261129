#!/usr/bin/env python3
"""Draw the 29 November 2026 news image: 33 stories, one 1024x1024 PNG.

Layout (own geometry): masthead, DATE CHECK bar, big-number strip, three
feature cards with hand-drawn spot illustrations, two-column list of the
remaining 30 stories, footer. No starter code, no copied renderer lines.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
M = 28                      # side margin
CW = W - 2 * M              # content width = 968

PAPER = (246, 242, 231)
INK = (22, 22, 22)
GRAY = (107, 107, 107)
FAINT = (168, 160, 143)
RED = (164, 31, 31)
NAVY = (29, 58, 92)
BLUE = (47, 102, 158)
TEAL = (23, 120, 110)
GOLD = (214, 148, 32)
CARD_BG = (255, 253, 247)

FDIR = "/usr/share/fonts/truetype/dejavu"


def fnt(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


F_TITLE = fnt("DejaVuSerif-Bold.ttf", 56)
F_DATE = fnt("DejaVuSans-Bold.ttf", 18)
F_BAR = fnt("DejaVuSans-Bold.ttf", 13)
F_BIGNUM = fnt("DejaVuSans-Bold.ttf", 30)
F_BIGLABEL = fnt("DejaVuSans.ttf", 11)
F_TAG = fnt("DejaVuSans-Bold.ttf", 11)
F_FHEAD = fnt("DejaVuSans-Bold.ttf", 17)
F_FBRIEF = fnt("DejaVuSans.ttf", 12)
F_NUM = fnt("DejaVuSans-Bold.ttf", 13)
F_LHEAD = fnt("DejaVuSans-Bold.ttf", 13)
F_LBRIEF = fnt("DejaVuSans.ttf", 10)
F_SECT = fnt("DejaVuSans-Bold.ttf", 13)
F_FOOT = fnt("DejaVuSans.ttf", 10)


def wrap(d, text, font, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_one(d, text, font, max_w):
    """Truncate with an ellipsis so text fits max_w pixels on one line."""
    if d.textlength(text, font=font) <= max_w:
        return text
    while text and d.textlength(text + "...", font=font) > max_w:
        text = text[:-1]
    return text + "..."


# ---------------------------------------------------------------- masthead
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

d.text((M, 18), "THE WORLD TODAY", font=F_TITLE, fill=INK)
date_txt = "SUNDAY 29 NOVEMBER 2026"
dw = d.textlength(date_txt, font=F_DATE)
d.text((W - M - dw, 38), date_txt, font=F_DATE, fill=RED)
d.line([(M, 88), (W - M, 88)], fill=INK, width=3)
d.line([(M, 93), (W - M, 93)], fill=INK, width=1)

# ------------------------------------------------------------- DATE CHECK bar
bar_y, bar_h = 102, 30
d.rectangle([M, bar_y, W - M, bar_y + bar_h], fill=NAVY)
bar_txt = ("DATE CHECK — Every story below happened, or was first reported, "
           "on Sunday 29 November 2026.")
d.text((M + 12, bar_y + 8), bar_txt, font=F_BAR, fill=(255, 255, 255))

# ---------------------------------------------------------- big-number strip
strip_y, strip_h = 142, 62
bigs = [
    ("79%", "Spain election turnout,\nhighest since democracy"),
    ("187", "PP + Vox seats,\nabove the 176 majority"),
    ("70+", "killed in Myanmar\nairstrikes over two days"),
    ("3,000,000", "Iranian rials per US\ndollar, a record low"),
    ("5,200", "US flights delayed Sunday\nby Thanksgiving storms"),
]
cell_w = CW / 5.0
for i, (num, label) in enumerate(bigs):
    cx = M + i * cell_w
    d.text((cx + 8, strip_y), num, font=F_BIGNUM, fill=RED)
    for j, line in enumerate(label.split("\n")):
        d.text((cx + 8, strip_y + 34 + j * 13), line, font=F_BIGLABEL, fill=GRAY)
    if i:
        d.line([(cx, strip_y + 2), (cx, strip_y + strip_h - 2)], fill=FAINT, width=1)
d.line([(M, strip_y + strip_h), (W - M, strip_y + strip_h)], fill=INK, width=2)

# ------------------------------------------------------------ feature cards
feat_y = 216
feat_h = 268
gap = 16
card_w = (CW - 2 * gap) // 3
art_h = 118


def card_frame(x):
    d.rectangle([x, feat_y, x + card_w, feat_y + feat_h], fill=CARD_BG,
                outline=INK, width=1)
    d.rectangle([x, feat_y, x + card_w, feat_y + art_h], fill=(232, 226, 210))
    d.line([(x, feat_y + art_h), (x + card_w, feat_y + art_h)], fill=INK, width=1)


def card_text(x, tag, head_lines, brief):
    ty = feat_y + art_h + 10
    d.text((x + 12, ty), tag, font=F_TAG, fill=RED)
    hy = ty + 18
    for i, line in enumerate(head_lines):
        d.text((x + 12, hy + i * 21), line, font=F_FHEAD, fill=INK)
    by = hy + len(head_lines) * 21 + 6
    for i, line in enumerate(wrap(d, brief, F_FBRIEF, card_w - 24)):
        d.text((x + 12, by + i * 15), line, font=F_FBRIEF, fill=(58, 58, 58))


# Card 1 — Spain: ballot box with a checked ballot paper.
x1 = M
card_frame(x1)
bx, by, bw, bh = x1 + 96, feat_y + 52, 120, 52
d.polygon([(bx - 8, by), (bx + bw + 8, by), (bx + bw, by - 12),
           (bx, by - 12)], fill=(122, 20, 20))          # lid
d.rectangle([bx, by, bx + bw, by + bh], fill=RED, outline=(122, 20, 20), width=2)
d.rectangle([bx + 38, by - 12, bx + 82, by - 8], fill=(30, 30, 30))  # slot
d.polygon([(bx + 46, by - 58), (bx + 92, by - 58), (bx + 88, by - 12),
           (bx + 50, by - 12)], fill=(255, 255, 255),
          outline=(120, 120, 120))                        # ballot paper
d.line([(bx + 56, by - 40), (bx + 64, by - 30), (bx + 82, by - 52)],
       fill=RED, width=4)                                 # check mark
card_text(x1, "01 · EUROPE",
          ["SPAIN VOTES OUT SANCHEZ", "PP + VOX WIN MAJORITY"],
          "Turnout topped 79%, a record. PP took 134 seats, Vox 53 — "
          "together 187, above the 176 majority. Feijoo is set to become PM.")

# Card 2 — Myanmar: rooftops under rising smoke columns.
x2 = M + card_w + gap
card_frame(x2)
d.rectangle([x2, feat_y, x2 + card_w, feat_y + art_h], fill=(52, 58, 66))
for k, sx in enumerate((x2 + 52, x2 + 148, x2 + 238)):
    for j in range(5):
        r = 11 - j
        d.ellipse([sx - r, feat_y + 66 - j * 14 - r,
                   sx + r, feat_y + 66 - j * 14 + r],
                  fill=(150 + j * 18, 150 + j * 18, 150 + j * 18))
d.polygon([(x2, feat_y + art_h), (x2, feat_y + 96), (x2 + 70, feat_y + 70),
           (x2 + 140, feat_y + 96), (x2 + 210, feat_y + 72),
           (x2 + card_w, feat_y + 96), (x2 + card_w, feat_y + art_h)],
          fill=(28, 30, 34))
card_text(x2, "02 · ASIA",
          ["MYANMAR AIRSTRIKES", "KILL 70+ IN TWO DAYS"],
          "A wedding, a school and a monastery were hit. The junta "
          "acknowledged one strike on state TV but denied civilian deaths.")

# Card 3 — Mike Love: sun, waves and a surfboard.
x3 = M + 2 * (card_w + gap)
card_frame(x3)
d.ellipse([x3 + card_w - 78, feat_y + 12, x3 + card_w - 30, feat_y + 60],
          fill=GOLD)                                      # sun
for wy, wcol in ((feat_y + 78, BLUE), (feat_y + 92, TEAL),
                 (feat_y + 106, BLUE)):
    pts = []
    for px in range(x3 + 10, x3 + card_w - 10, 8):
        pts.append((px, wy + (6 if (px // 16) % 2 else -6)))
    d.line(pts, fill=wcol, width=3)                       # waves
d.polygon([(x3 + 60, feat_y + 22), (x3 + 88, feat_y + 14),
           (x3 + 126, feat_y + 58), (x3 + 98, feat_y + 68)],
          fill=(255, 255, 255), outline=RED)             # surfboard
d.line([(x3 + 62, feat_y + 24), (x3 + 124, feat_y + 56)],
       fill=RED, width=2)                                 # board stripe
card_text(x3, "03 · AMERICAS",
          ["BEACH BOYS CO-FOUNDER", "MIKE LOVE DIES AT 85"],
          "He co-wrote and sang 'Surfin' USA' and 'California Girls'. "
          "The cause was cardiac arrest; he died surrounded by family.")

# ---------------------------------------------------------------- list header
list_head_y = 500
d.text((M, list_head_y), "THE DAY IN BRIEF — 30 MORE STORIES",
       font=F_SECT, fill=INK)
d.line([(M, list_head_y + 20), (W - M, list_head_y + 20)], fill=INK, width=2)

# -------------------------------------------------------------------- the list
ROWS = [
    ("04", "ECUADOR VOTES IN LOCAL ELECTIONS",
     "13.8m voters chose 5,749 officials incl. 222 mayors; first local vote under Noboa"),
    ("05", "STORMS SNARL BUSIEST THANKSGIVING TRAVEL DAY",
     "5,200+ flights delayed, 100+ cancelled as a storm swept the middle US"),
    ("06", "WORLD AQUATICS PULLS TWO EVENTS FROM CANADA",
     "Diving World Cup moves to Mexico after Canada's entry curbs on Russians"),
    ("07", "SHIFFRIN THIRD IN KILLINGTON SLALOM",
     "Camille Rast wins by 0.09; Shiffrin third, 0.59 back, in season's first slalom"),
    ("08", "WORLD ATHLETES OF THE YEAR: DOS SANTOS, RUSSELL",
     "Both unbeaten in 2026; WRs 45.80 in the 400m hurdles, 12.09 in the 100m hurdles"),
    ("09", "EPA: NO LEAD RISE AFTER 5-TON AZIDE BLAST",
     "38 water samples clean; Zeldin defended the 25 Nov blast on Fox on Sunday"),
    ("10", "UBER DRIVER YUSUF DIES; MURDER CHARGE TO FOLLOW",
     "Attacked 14 Nov in Hopkins, Minnesota; prosecutors to seek second-degree murder"),
    ("11", "NFL SUNDAY: GIANTS RALLY PAST COLTS 34-30",
     "Gipson's 67-yard punt-return TD with 6:48 left; Texans beat Ravens 26-23 in OT"),
    ("12", "ALBANIA PROTESTS, DAY TWO: 12 MORE HURT",
     "Stones and Molotovs in Tirana after 60+ were hurt on Saturday"),
    ("13", "RUSSIA AND UKRAINE TRADE RECORD DRONE BARRAGES",
     "Russia says 1,017 drones downed, second straight night above 1,000"),
    ("14", "UK BENEFITS DEPARTMENT HIT BY CYBERATTACK",
     "Systems offline; benefits payments unaffected, the department said"),
    ("15", "EUROSTAR CANCELS LONDON-BOUND TRAINS",
     "Services ES 9117 and ES 9039 axed; ES 9143 skipped Amsterdam"),
    ("16", "GREEK DEPUTY MINISTER QUITS AFTER 15 DAYS",
     "Liakos quit over 1.4m euros in contracts tied to his sisters' firms"),
    ("17", "HALK TV OWNER TELLS BBC: CHANNEL \"DESTROYED\"",
     "Nine arrested incl. two anchors; trustee took control in October"),
    ("18", "ISRAEL APPROVES GAZA STABILISATION FORCE PILOT",
     "Five countries commit troops: Morocco, Indonesia, Kazakhstan, Kosovo, Albania"),
    ("19", "IRAN'S RIAL CROSSES 3 MILLION PER DOLLAR",
     "October CPI up 88.7% year on year; food prices up 112.6%"),
    ("20", "UN CHIEF \"SHOCKED\" AS STRIKE KILLS TWO MSF STAFF",
     "Drone hit a Gaza City clinic on 27 Nov; 17 MSF staff killed since Oct 2023"),
    ("21", "HOUTHIS FIRE MISSILE AT JIZAN; SAUDIS WARN RAS ISA",
     "Ballistic missile from Saada; coalition says launch platform destroyed"),
    ("22", "SUDAN DRONE STRIKES KILL 14 CIVILIANS",
     "Monitors blame army drones in West Kordofan; a vehicle and a market hit"),
    ("23", "ARMED GANGS KILL 14, RAZE VILLAGES IN NIGERIA",
     "Gunmen razed villages in Borgu district, destroying 50+ homes and 35 shops"),
    ("24", "NIGER SANCTIONS CNPC OVER $5B OIL REVENUE",
     "Seven sanctions incl. withdrawing licences for unexploited Agadem fields"),
    ("25", "BANK OF GHANA CONFIRMS CYBERATTACKS ON BANKS",
     "Emergency limits on mobile money and wallets; deposits not compromised"),
    ("26", "SUDANESE CIVILIAN GROUPS BACK TRUCE AT SWISS TALKS",
     "Six points agreed at Nyon, incl. merging the Quad and Quintet tracks"),
    ("27", "BURHAN ACCUSES FOUR NEIGHBOURS OF HOSTING RSF",
     "South Sudan, Ethiopia, Chad and Libya named; $5m for wounded fighters"),
    ("28", "SHENZHOU-23 BRINGS HOME PAKISTAN'S 1ST ASTRONAUT",
     "Zeeshan Ali is the first foreign astronaut on the Tiangong station"),
    ("29", "JHARKHAND CRASH KILLS 13 PILGRIMS, INCL. 4 CHILDREN",
     "SUV crash on NH-33 at 2 a.m.; lone survivor hospitalised"),
    ("30", "SOUTH KOREA'S LEE: KIM CHINA VISIT \"POSSIBLE\"",
     "Lee also seeks the wartime OPCON transfer 'at an early date'"),
    ("31", "BOJ LIKELY TO RAISE RATES IN DECEMBER",
     "Maeda: December hike to 1.5% possible; a forecast, not a decision"),
    ("32", "VICTORIA COALITION LANDSLIDE ENDS 12 YEARS OF LABOR",
     "Jess Wilson, 36, premier-elect; Labor fell to 18%, behind One Nation at 20%"),
    ("33", "BLACK FRIDAY ONLINE SALES HIT RECORD $82.7B",
     "Salesforce: global sales +5% year on year; US $19.1B; AI referrals doubled"),
]

list_y = 530
row_h = 29
col_w = (CW - 24) // 2
for i, (num, head, brief) in enumerate(ROWS):
    col = i // 15
    row = i % 15
    x = M + col * (col_w + 24)
    y = list_y + row * row_h
    d.text((x, y), num, font=F_NUM, fill=RED)
    hx = x + 28
    d.text((hx, y), fit_one(d, head, F_LHEAD, col_w - 28), font=F_LHEAD, fill=INK)
    d.text((hx, y + 15), fit_one(d, brief, F_LBRIEF, col_w - 28),
           font=F_LBRIEF, fill=GRAY)

# --------------------------------------------------------------------- footer
foot_y = 978
d.line([(M, foot_y), (W - M, foot_y)], fill=INK, width=1)
d.text((M, foot_y + 8),
       "Sources: Reuters · AP · CNN · USA TODAY · AAP · KSTP · Fox News and others — see STORIES.md",
       font=F_FOOT, fill=GRAY)
right = "SUNDAY 29 NOVEMBER 2026 · PAGE 1 OF 1"
d.text((W - M - d.textlength(right, font=F_FOOT), foot_y + 8),
       right, font=F_FOOT, fill=GRAY)

img.save(OUT, "PNG")
print("saved", OUT, img.size)
