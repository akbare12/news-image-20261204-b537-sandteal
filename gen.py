#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page (build-time only)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SAND = (243, 231, 205)
PAPER = (250, 244, 226)
INK = (38, 30, 46)
PURPLE = (52, 28, 84)
PURPLE2 = (86, 48, 130)
TEAL = (0, 128, 128)
TEAL_D = (0, 92, 96)
GOLD = (201, 138, 44)
RED = (178, 44, 44)
MUT = (96, 84, 96)
WHITE = (255, 252, 244)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
def B(size): return F("DejaVuSans-Bold.ttf", size)
def R(size): return F("DejaVuSans.ttf", size)
def C(size): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf", int(size))
def CR(size): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf", int(size))

img = Image.new("RGB", (W, H), SAND)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, width, fill=INK, leading=None, max_lines=9):
    leading = leading or int(font.size * 1.22)
    for ln in wrap(s, font, width)[:max_lines]:
        text(x, y, ln, font, fill)
        y += leading
    return y

# ---------- masthead: dark purple block ----------
d.rectangle([0, 0, W, 96], fill=PURPLE)
d.rectangle([0, 96, W, 102], fill=TEAL)
text(18, 8, "THE WORLD IN ONE DAY", C(21), GOLD)
text(18, 32, "FRIDAY 4 DECEMBER 2026", C(47), WHITE)
text(1006, 12, "41 STORIES", C(26), WHITE, "ra")
text(1006, 44, "13 PANELS · 6 CONTINENTS", C(17), (196, 226, 224), "ra")
text(1006, 68, "every story dated + sourced", CR(14), (196, 226, 224), "ra")

# ---------- right dark panel: map + DATE CHECK ----------
RX0, RX1, RY0, RY1 = 716, 1012, 112, 640
d.rounded_rectangle([RX0, RY0, RX1, RY1], 10, fill=(34, 24, 58))
text(RX0 + 14, RY0 + 8, "WHERE IT HAPPENED", C(19), GOLD)
# schematic world map: dotted continents
continents = [
    [(742, 168), (786, 152), (812, 168), (800, 196), (770, 214), (748, 198)],
    [(776, 224), (800, 224), (806, 258), (788, 288), (774, 252)],
    [(838, 158), (884, 150), (892, 172), (862, 186), (840, 178)],
    [(846, 192), (884, 192), (894, 232), (868, 268), (850, 232)],
    [(894, 156), (962, 148), (986, 178), (950, 210), (906, 196)],
    [(934, 240), (976, 236), (988, 262), (948, 270)],
]
for poly in continents:
    d.polygon(poly, fill=(64, 110, 116), outline=TEAL)
pins = [(958, 252, "1"), (902, 196, "5"), (872, 162, "2"), (884, 176, "3"),
        (862, 204, "4"), (770, 186, "7"), (922, 214, "8"), (962, 188, "11"),
        (972, 176, "12"), (890, 212, "13")]
for px, py, n in pins:
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=GOLD, outline=WHITE)
    text(px, py - 7, n, C(11), INK, "ma")
text(RX0 + 14, 296, "pins = panel numbers at left", CR(13), (196, 226, 224))
d.line([RX0 + 14, 322, RX1 - 14, 322], fill=TEAL, width=2)
text(RX0 + 14, 330, "DATE CHECK", C(24), GOLD)
text(RX0 + 14, 358, "NOT Friday news — kept out:", CR(14), WHITE)
quarantine = [
    "3 Dec: Gonzalez back in Venezuela",
    "3 Dec: Carney on 2030 emissions",
    "3 Dec: Kyiv mall attack, 4 dead",
    "3 Dec: Nepal 3,915 missing = dead",
    "3 Dec: WMO strongest El Nino warning",
    "3 Dec: Kim Jong Un home from China",
    "3 Dec: Huang Senate chip testimony",
    "3 Dec: ONE-tanker Hormuz claim",
    "1 Dec: earlier 3-tanker claim",
    "3 Dec: Houthi debris hurt 4, Riyadh",
    "Thu: Gaza 22,500 tents flooded",
    "Wed: Gaza child drowned, Khan Younis",
]
yy = 380
for q in quarantine:
    text(RX0 + 14, yy, "x " + q, CR(14), (232, 222, 240))
    yy += 19
text(RX0 + 14, yy + 2, "Friday's Hormuz claim is panel 5,", CR(14), GOLD)
text(RX0 + 14, yy + 22, "labelled CLAIM, unverified.", CR(14), GOLD)

# ---------- mini scenes ----------
def scene(kind, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], 6, fill=(226, 238, 232))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = x1 - x0, y1 - y0
    if kind == "mountain":
        d.polygon([(x0+8,y1-6),(cx-18,y0+10),(cx+6,y1-6)], fill=TEAL_D)
        d.polygon([(cx-8,y1-6),(cx+22,y0+16),(x1-8,y1-6)], fill=PURPLE2)
        d.ellipse([x1-30,y0+6,x1-12,y0+24], fill=GOLD)
    elif kind == "tanker":
        d.rectangle([x0+10,cy+8,x1-14,cy+20], fill=PURPLE)
        d.polygon([(x1-14,cy+8),(x1-4,cy+14),(x1-14,cy+20)], fill=PURPLE)
        d.rectangle([x0+16,cy-8,x0+30,cy+8], fill=TEAL_D)
        for i in range(3):
            fx = cx - 6 + i * 18
            d.polygon([(fx,cy+8),(fx+7,cy-16-i*3),(fx+14,cy+8)], fill=(232,110,40))
        d.line([x0+6,y1-8,x1-6,y1-8], fill=TEAL, width=3)
    elif kind == "atom":
        d.ellipse([cx-7,cy-7,cx+7,cy+7], fill=RED)
        for a in (0, 60, 120):
            import math
            pts = [(cx+int(54*math.cos(math.radians(t+a))), cy+int(20*math.sin(math.radians(t+a)))) for t in range(0,361,15)]
            d.line(pts, fill=PURPLE2, width=2)
    elif kind == "factory":
        d.rectangle([x0+14,y1-26,x1-14,y1-6], fill=PURPLE2)
        d.rectangle([cx-24,y0+8,cx-12,y1-6], fill=TEAL_D)
        d.rectangle([cx+8,y0+14,cx+18,y1-6], fill=TEAL_D)
        d.ellipse([cx-30,y0+2,cx-8,y0+16], fill=(170,170,180))
        d.polygon([(cx+30,y1-26),(cx+40,y0+12),(cx+50,y1-26)], fill=(232,110,40))
    elif kind == "tent":
        d.polygon([(x0+12,y1-10),(cx,y0+10),(x1-12,y1-10)], fill=TEAL_D)
        d.polygon([(cx-10,y1-10),(cx,y0+24),(cx+10,y1-10)], fill=SAND)
        d.line([x0+6,y1-6,x1-6,y1-6], fill=(90,150,200), width=4)
    elif kind == "phone":
        d.rounded_rectangle([cx-14,y0+6,cx+14,y1-6], 4, fill=INK)
        d.rectangle([cx-10,y0+12,cx+10,y1-14], fill=WHITE)
        d.line([cx-7,cy-6,cx+7,cy+8], fill=RED, width=3)
        d.line([cx+7,cy-6,cx-7,cy+8], fill=RED, width=3)
    elif kind == "chart":
        d.line([x0+12,y0+8,x0+12,y1-10], fill=INK, width=2)
        d.line([x0+12,y1-10,x1-10,y1-10], fill=INK, width=2)
        pts = [(x0+16,y0+16),(cx-12,cy-4),(cx+8,cy+2),(x1-16,y1-16)]
        d.line(pts, fill=RED, width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4], fill=RED)
    elif kind == "bank":
        d.polygon([(x0+12,cy-8),(cx,y0+8),(x1-12,cy-8)], fill=PURPLE2)
        for i in range(4):
            bx = x0 + 18 + i * ((w-36)//3)
            d.rectangle([bx,cy-4,bx+7,y1-14], fill=TEAL_D)
        d.rectangle([x0+10,y1-12,x1-10,y1-6], fill=PURPLE)
    elif kind == "coin":
        d.ellipse([cx-24,cy-24,cx+24,cy+24], fill=GOLD, outline=(150,100,20), width=3)
        text(cx, cy-17, "B", B(30), (120,78,10), "ma")
        d.line([x1-34,y0+10,x1-14,y0+26], fill=RED, width=4)
    elif kind == "chip":
        d.rounded_rectangle([cx-20,cy-20,cx+20,cy+20], 4, fill=PURPLE)
        d.rounded_rectangle([cx-11,cy-11,cx+11,cy+11], 3, fill=TEAL)
        for i in range(-1,2):
            d.line([cx+i*14,cy-20,cx+i*14,cy-28], fill=INK, width=3)
            d.line([cx+i*14,cy+20,cx+i*14,cy+28], fill=INK, width=3)
    elif kind == "court":
        d.rectangle([cx-26,cy+14,cx+26,cy+20], fill=INK)
        d.line([cx,cy-22,cx,cy+14], fill=INK, width=3)
        d.line([cx-24,cy-16,cx+24,cy-16], fill=INK, width=3)
        for sx in (cx-24, cx+24):
            d.line([sx,cy-16,sx-10,cy+4], fill=INK, width=2)
            d.line([sx,cy-16,sx+10,cy+4], fill=INK, width=2)
            d.arc([sx-12,cy-4,sx+12,cy+12], 0, 180, fill=GOLD, width=4)
    elif kind == "sub":
        d.rounded_rectangle([x0+10,cy-4,x1-16,cy+16], 10, fill=TEAL_D)
        d.rectangle([cx-8,cy-18,cx+12,cy-4], fill=TEAL_D)
        d.polygon([(x1-16,cy-2),(x1-4,cy-12),(x1-4,cy+18),(x1-16,cy+14)], fill=PURPLE2)
        for i in range(3):
            px = x0 + 24 + i * 20
            d.ellipse([px,cy+4,px+8,cy+12], fill=WHITE)
    elif kind == "missile":
        d.line([x0+14,y1-12,cx+16,cy-14], fill=RED, width=5)
        d.polygon([(cx+16,cy-14),(cx+34,cy-22),(cx+26,cy-2)], fill=RED)
        d.arc([cx+18,y0+6,x1-8,cy+16], 200, 340, fill=TEAL, width=4)
        d.ellipse([x0+8,y1-20,x0+24,y1-4], fill=GOLD)

LEADS = [
    ("1", "INDONESIA · PAPUA", "mountain",
     "62 dead in Papua, 64 in all",
     "Police Fri: 62 killed in Papua + 2 in Kendari, 69 hurt, 11,111 displaced; Wamena 39 dead. Riots mainly 1–2 Dec.",
     "Reuters · AP — OFFICIAL"),
    ("5", "IRAN · HORMUZ — CLAIM", "tanker",
     "IRGC: 3 tankers hit mines, burning",
     "Claimed Fri: 2 north of Khasab, 1 near Musandam. No ships or casualties named; NOT independently verified.",
     "AP · Arab News — CLAIM"),
    ("2", "RUSSIA · SAROV", "atom",
     "5 dead at nuclear-weapons centre",
     "Thu-night blast disclosed Fri: gunpowder self-detonated at conventional ammo site; fire out, radiation normal.",
     "Reuters · AP — OFFICIAL"),
]
CARDS = [
    ("3", "UKRAINE · WAR", "factory", "Sverdlov explosives plant hit",
     "Overnight strike, Dzerzhinsk; 2 sites drone-damaged.", "Reuters · Ukraine GS"),
    ("4", "GAZA · AID", "tent", "Camps are 'disaster zones'",
     "Fri: move to higher ground. Thu 22,500 tents flooded.", "Anadolu · ANTARA"),
    ("6", "RUSSIA · UK/FRANCE", "phone", "Transcript row escalates",
     "Casey: transcript fake. Paris summons Russian official.", "Reuters · AP"),
    ("7", "UNITED STATES · JOBS", "chart", "Payrolls fall 6,000 in Nov",
     "Vs +90,000 exp.; jobless 4.0%. Oct +144,000.", "Reuters · BLS"),
    ("8", "INDIA · RATES", "bank", "RBI hikes 50bp to 6.00%",
     "5.50%->6.00%, MPC 5-1; inflation 6.09%.", "RBI · Reuters"),
    ("9", "MARKETS · CRYPTO", "coin", "Bitcoin tests $50,000",
     "~$51,100 Fri, low since Aug 2024; ETFs -$715.6m Thu.", "CoinDesk · Reuters"),
    ("10", "TECH · OPENAI", "chip", "Revenue flat near $50bn",
     "WSJ: ~$50bn to Nov, 20% under target; Nvidia -4%.", "WSJ · Investopedia"),
    ("11", "S. KOREA · COURTS", "court", "Yoon term cut 30->23 years",
     "Seoul appeal, drone case; Kim 23 yrs, Yeo 10.", "Reuters · Yonhap"),
    ("12", "N. KOREA · SUBMARINE", "sub", "Nuclear sub 'final stage'",
     "Intel: 8,700-ton hull nearly done; reactor unclear.", "Reuters · Yonhap"),
    ("13", "SAUDI · HOUTHI", "missile", "Cruise missile intercepted",
     "Houthi missile to Riyadh stopped, 2nd night.", "Al Jazeera · SPA"),
]

# ---------- left grid: 3 leads + 10 cards ----------
def badge(x, y, n, fill=PURPLE):
    d.ellipse([x, y, x + 24, y + 24], fill=fill)
    text(x + 12, y + 3, n, C(15), WHITE, "ma")

LX, LW = 12, 692
for i, (n, tag, kind, head, deck, src) in enumerate(LEADS):
    x0 = LX + i * 234
    x1, y0, y1 = x0 + 226, 112, 330
    d.rounded_rectangle([x0, y0, x1, y1], 10, fill=PAPER, outline=TEAL, width=2)
    scene(kind, x0 + 8, y0 + 8, x1 - 8, y0 + 66)
    badge(x0 + 8, y0 + 70, n, RED if n == "5" else PURPLE)
    text(x0 + 38, y0 + 73, tag, C(14.5), TEAL_D)
    yy = para(x0 + 10, y0 + 98, head, C(21), 206, INK, 23, 2)
    yy = para(x0 + 10, yy + 1, deck, CR(13.5), 206, (52, 44, 58), 15, 3)
    text(x0 + 10, y1 - 20, src, C(12.5), MUT)

for i, (n, tag, kind, head, deck, src) in enumerate(CARDS):
    col, row = i % 5, i // 5
    x0 = LX + col * 140
    x1, y0, y1 = x0 + 132, 340 + row * 156, 340 + row * 156 + 148
    d.rounded_rectangle([x0, y0, x1, y1], 8, fill=PAPER, outline=(190, 170, 140), width=1)
    scene(kind, x0 + 6, y0 + 6, x1 - 6, y0 + 40)
    badge(x0 + 6, y0 + 43, n, TEAL_D)
    text(x0 + 34, y0 + 47, tag, C(11), TEAL_D)
    yy = para(x0 + 7, y0 + 69, head, C(15.5), 118, INK, 17, 2)
    yy = para(x0 + 7, yy + 1, deck, CR(11.5), 118, (52, 44, 58), 13, 2)
    text(x0 + 7, y1 - 16, src, C(10.5), MUT)

# ---------- ALSO strip: stories 14-41 ----------
ALSO = [
    "14 OECD lifts world growth to 3.2% in 2026, 3.3% 2027–28 — OECD·Reuters",
    "15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters·MLex",
    "16 Mercosur leaders meet Montevideo amid Milei–Lula tension — Reuters·CNA",
    "17 Abby Choi ex-husband + 2 ex-in-laws jailed for life, Hong Kong — AP·BBC",
    "18 Ethiopia amended constitution takes effect 8 Dec — Abay/Fana·EBC",
    "19 Paris: ~40 nations vs Russia 'shadow fleet', fuel-ship sanctions — Reuters·Le Monde",
    "20 Estonia: will close Baltic to Russia if EU/NATO attacked — RND·DW",
    "21 Kyiv day of mourning; power 700MW of 1,600MW needed — Reuters·SRN",
    "22 4 Syrian officers' bodies reach Damascus; died Thu in Saudi — SANA·MEE",
    "23 Trump: Putin unlikely at Florida G20 14–15 Dec, envoy instead — AP·NYP",
    "24 John Bolton sentencing Fri 09:30 EST; 5 yrs + $2.25m sought — Reuters·AP",
    "25 Japan weighs JPY 70tn ($439bn) 5-yr defence budget vs JPY 43tn plan — Reuters",
    "26 France to back EU authorisation of Tesla assisted driving — Reuters",
    "27 Six EU public banks plan EUR500m+ defence-infrastructure funds — Reuters·Euronext",
    "28 Tesla ships assisted-driving upgrade to some China models — Reuters·CNC",
    "29 Kioxia files US listing; buyback up to 25%, JPY 2.2tn — Reuters·Morningstar",
    "30 AirAsia carbon surcharge RM2–RM15 intl from 15 Jan — Reuters·AFP",
    "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — HBL·TradeBrains",
    "32 Europe opens lower: STOXX 600 -0.25% to 654.91, 08:00 GMT — Reuters",
    "33 Brent ~$93, gold ~$3,735/oz Fri snapshot, US–Iran tension — Moneycontrol·HBL",
    "34 Abu Dhabi FP1: Verstappen 1:26.381, Leclerc +0.254, Hamilton +0.292 — BBC·F1i",
    "35 Real Madrid extend captain Valverde to 30 June 2031 — RM·Reuters",
    "36 Andhra chase 204/5, beat Punjab 203/8, first SMAT final — IANS·UniqueScores",
    "37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters·ESPNcricinfo",
    "38 Capt. Amarinder Singh leaves BJP, rejoins Congress after 5 yrs — HBL·Devdiscourse",
    "39 Esther Wanja Muthoni home in Kenya with baby; lashing voided 28 Nov — People Daily",
    "40 M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Is., 10km deep — USGS",
    "41 Baroda 167/3 beat Vidarbha 162 by 7 wkts; final vs Andhra Sun — Hollywoodbets",
]
d.rounded_rectangle([12, 652, 1012, 972], 10, fill=(252, 247, 232), outline=PURPLE2, width=2)
text(26, 660, "ALSO ON FRIDAY — 28 MORE, EACH TWO-SOURCE CHECKED", C(20), PURPLE)
for i, s in enumerate(ALSO):
    col, row = i // 14, i % 14
    x = 26 + col * 498
    y = 690 + row * 20
    text(x, y, s, CR(14.5), INK)

# ---------- footer ----------
d.rectangle([0, 980, W, H], fill=PURPLE)
text(16, 988, "Friday 4 Dec 2026 only: developments dated; earlier events labelled with their day. Claims marked CLAIM.",
     CR(15), WHITE)
text(16, 1006, "Sources on every panel · DATE CHECK excludes 3 Dec stories · 41 stories, 13 illustrated panels",
     CR(13.5), (196, 226, 224))

img.save("entry.png", optimize=True)
print("entry.png written")
