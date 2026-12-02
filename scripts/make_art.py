"""Generate the blueprint-style SVG illustrations in src/assets/images/art/.

Each slot on the site gets its own drawing so no image repeats across pages.
Run: python scripts/make_art.py
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "assets", "images", "art")
W, H = 1200, 800

PALETTES = {
    "slate": ("#0F172A", "#1E293B", "#CBD5E1", "#E8A300"),
    "night": ("#0B1220", "#172554", "#BFDBFE", "#E8A300"),
    "field": ("#052E2B", "#134E4A", "#A7F3D0", "#E8A300"),
    "clay":  ("#F4EFE6", "#E6E2DA", "#334155", "#C28A00"),
}


class Art:
    def __init__(self, palette):
        self.bg0, self.bg1, self.ink, self.gold = PALETTES[palette]
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def line(self, x1, y1, x2, y2, w=2, gold=False, op=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        c = self.gold if gold else self.ink
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" opacity="{op}"{d}/>')

    def rect(self, x, y, w, h, sw=2, gold=False, fill="none", op=1, rx=0):
        c = self.gold if gold else self.ink
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}" opacity="{op}"/>')

    def circle(self, cx, cy, r, sw=2, gold=False, fill="none", op=1, dash=None):
        c = self.gold if gold else self.ink
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}" opacity="{op}"{d}/>')

    def path(self, d, sw=2, gold=False, fill="none", op=1, dash=None):
        c = self.gold if gold else self.ink
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"{da}/>')

    def text(self, x, y, s, size=18, gold=False, op=0.8, anchor="start", weight=600):
        c = self.gold if gold else self.ink
        self.add(f'<text x="{x}" y="{y}" font-family="Manrope, Segoe UI, Helvetica, Arial, sans-serif" font-size="{size}" font-weight="{weight}" letter-spacing="2" fill="{c}" opacity="{op}" text-anchor="{anchor}">{s}</text>')

    # composite primitives ---------------------------------------------------
    def panel(self, x, y, w, h, cols=4, rows=2, gold=False, sw=2):
        self.rect(x, y, w, h, sw=sw, gold=gold)
        for i in range(1, cols):
            self.line(x + w * i / cols, y, x + w * i / cols, y + h, w=1, gold=gold, op=0.6)
        for j in range(1, rows):
            self.line(x, y + h * j / rows, x + w, y + h * j / rows, w=1, gold=gold, op=0.6)

    def tilted_panel(self, x, y, w, h, skew=40, cols=4, gold=False):
        p = [(x + skew, y), (x + w + skew, y), (x + w, y + h), (x, y + h)]
        self.path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in p) + " Z", gold=gold)
        for i in range(1, cols):
            t = i / cols
            self.line(x + skew + w * t, y, x + w * t, y + h, w=1, gold=gold, op=0.6)
        self.line(x + skew / 2, y + h / 2, x + w + skew / 2, y + h / 2, w=1, gold=gold, op=0.6)

    def battery(self, x, y, w, h, level=0.7):
        self.rect(x, y, w, h, sw=2.5, rx=6)
        self.rect(x + w * 0.35, y - 12, w * 0.3, 12, sw=2.5)
        self.rect(x + 8, y + h - 8 - (h - 16) * level, w - 16, (h - 16) * level, sw=0, fill=self.gold, op=0.85)

    def sun(self, cx, cy, r):
        self.circle(cx, cy, r, gold=True, sw=2.5)
        for k in range(12):
            a = k * math.pi / 6
            self.line(cx + math.cos(a) * (r + 12), cy + math.sin(a) * (r + 12),
                      cx + math.cos(a) * (r + 30), cy + math.sin(a) * (r + 30), w=2.5, gold=True)

    def drop(self, cx, cy, s, gold=False, sw=2.5):
        self.path(f"M{cx},{cy - s} C{cx + s * 0.9},{cy - s * 0.1} {cx + s * 0.75},{cy + s * 0.8} {cx},{cy + s * 0.8} "
                  f"C{cx - s * 0.75},{cy + s * 0.8} {cx - s * 0.9},{cy - s * 0.1} {cx},{cy - s} Z", gold=gold, sw=sw)

    def house(self, x, y, w, h):
        self.path(f"M{x},{y + h * 0.4} L{x + w / 2},{y} L{x + w},{y + h * 0.4}", sw=3)
        self.rect(x + w * 0.08, y + h * 0.36, w * 0.84, h * 0.64, sw=3)
        self.rect(x + w * 0.42, y + h * 0.68, w * 0.16, h * 0.32, sw=2)
        self.rect(x + w * 0.18, y + h * 0.5, w * 0.16, h * 0.14, sw=2)
        self.rect(x + w * 0.66, y + h * 0.5, w * 0.16, h * 0.14, sw=2)

    def arrow(self, x1, y1, x2, y2, gold=True, dash="10 8"):
        self.line(x1, y1, x2, y2, w=2.5, gold=gold, dash=dash)
        a = math.atan2(y2 - y1, x2 - x1)
        for s in (-0.45, 0.45):
            self.line(x2, y2, x2 - 16 * math.cos(a + s), y2 - 16 * math.sin(a + s), w=2.5, gold=gold)

    def node(self, x, y, label, w=170, gold=False):
        self.rect(x - w / 2, y - 32, w, 64, sw=2.5, gold=gold, rx=4)
        self.text(x, y + 6, label, size=16, anchor="middle", op=0.9, gold=gold)

    def person(self, x, y, s=1.0, gold=False):
        self.circle(x, y, 14 * s, gold=gold)
        self.path(f"M{x - 24 * s},{y + 62 * s} Q{x - 22 * s},{y + 22 * s} {x},{y + 22 * s} Q{x + 22 * s},{y + 22 * s} {x + 24 * s},{y + 62 * s}", gold=gold)

    def render(self, fig, caption):
        grid = []
        for gx in range(0, W + 1, 40):
            grid.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="{self.ink}" stroke-width="{1 if gx % 200 else 1.4}" opacity="{0.05 if gx % 200 else 0.12}"/>')
        for gy in range(0, H + 1, 40):
            grid.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{self.ink}" stroke-width="{1 if gy % 200 else 1.4}" opacity="{0.05 if gy % 200 else 0.12}"/>')
        frame = (f'<rect x="30" y="30" width="{W - 60}" height="{H - 60}" fill="none" stroke="{self.ink}" stroke-width="1.5" opacity="0.35"/>'
                 f'<line x1="30" y1="{H - 86}" x2="{W - 30}" y2="{H - 86}" stroke="{self.ink}" stroke-width="1" opacity="0.3"/>')
        title = (f'<text x="56" y="{H - 48}" font-family="Manrope, Segoe UI, Helvetica, Arial, sans-serif" font-size="17" font-weight="700" letter-spacing="3" fill="{self.gold}">FIG. {fig:02d}</text>'
                 f'<text x="160" y="{H - 48}" font-family="Manrope, Segoe UI, Helvetica, Arial, sans-serif" font-size="17" font-weight="600" letter-spacing="3" fill="{self.ink}" opacity="0.8">{caption.upper().replace("&AMP;", "&amp;")}</text>'
                 f'<text x="{W - 56}" y="{H - 48}" text-anchor="end" font-family="Manrope, Segoe UI, Helvetica, Arial, sans-serif" font-size="15" font-weight="600" letter-spacing="3" fill="{self.ink}" opacity="0.5">NORTHLITE SOLAR</text>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{caption}">'
                f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{self.bg0}"/><stop offset="1" stop-color="{self.bg1}"/></linearGradient></defs>'
                f'<rect width="{W}" height="{H}" fill="url(#bg)"/>' + "".join(grid) + frame + "".join(self.parts) + title + "</svg>")


# --- one function per illustration ---------------------------------------------
def solar_storage(a):
    a.sun(980, 170, 50)
    for i in range(3):
        a.tilted_panel(150 + i * 230, 260, 190, 120, cols=4)
        a.line(205 + i * 230, 380, 205 + i * 230, 470)
    a.line(180, 470, 900, 470, w=3)
    a.battery(860, 330, 120, 220, 0.75)
    a.arrow(760, 420, 845, 420)


def globe_routes(a):
    a.circle(600, 330, 230, sw=2.5)
    for k in (-0.66, -0.33, 0, 0.33, 0.66):
        a.path(f"M{600 - 230 * math.sqrt(1 - k * k)},{330 + 230 * k} L{600 + 230 * math.sqrt(1 - k * k)},{330 + 230 * k}", sw=1, op=0.5)
    for rx in (80, 160, 220):
        a.path(f"M600,100 A{rx},230 0 0 0 600,560 A{rx},230 0 0 0 600,100", sw=1, op=0.5)
    a.circle(470, 240, 10, gold=True, fill=a.gold)
    a.circle(680, 380, 10, gold=True, fill=a.gold)
    a.path("M470,240 Q560,140 680,380", gold=True, sw=3, dash="12 8")
    a.text(450, 215, "MARYLAND", size=15, anchor="end", gold=True, op=1)
    a.text(700, 400, "GHANA", size=15, gold=True, op=1)


def capital_water_voice(a):
    for i, h in enumerate((140, 210, 260, 330)):
        a.rect(140 + i * 80, 560 - h, 50, h, sw=2.5, gold=(i == 3))
    a.line(110, 560, 480, 560, w=3)
    a.drop(640, 360, 120, gold=True)
    for r in (60, 100, 140):
        a.path(f"M{900},{360 - r} A{r},{r} 0 0 1 {900},{360 + r}", sw=2.5, op=1 - r / 250)
    a.rect(850, 320, 40, 80, sw=2.5, rx=6)


def forum_hero(a):
    a.rect(470, 200, 260, 150, sw=3)
    a.line(600, 350, 600, 420, w=3)
    a.text(600, 285, "FORUM", size=26, anchor="middle", gold=True, op=1, weight=700)
    a.rect(540, 420, 120, 60, sw=3)
    for row in range(3):
        for c in range(9):
            a.person(200 + c * 100 + (row % 2) * 50, 520 + row * 40, s=0.6, gold=(row == 0 and c == 4))


def silver_spring_calendar(a):
    xs = [120, 220, 300, 420, 520, 600]
    hs = [260, 380, 220, 430, 300, 200]
    for x, h in zip(xs, hs):
        a.rect(x, 640 - h - 60, 80, h, sw=2.5)
        for wy in range(640 - h - 30, 560, 40):
            a.line(x + 15, wy, x + 65, wy, w=1, op=0.5)
    a.line(80, 580, 700, 580, w=3)
    a.rect(780, 170, 300, 300, sw=3, rx=6)
    a.rect(780, 170, 300, 60, sw=0, fill=a.gold, op=0.9)
    for r in range(4):
        for c in range(5):
            a.rect(800 + c * 56, 250 + r * 52, 40, 36, sw=1.5, gold=(r == 1 and c == 3), fill=(a.gold if (r == 1 and c == 3) else "none"), op=0.8)


def roundtable(a):
    a.circle(600, 330, 120, sw=3)
    a.circle(600, 330, 60, sw=1.5, dash="6 6", op=0.6)
    for k in range(10):
        t = k * 2 * math.pi / 10
        x, y = 600 + math.cos(t) * 200, 330 + math.sin(t) * 200
        a.circle(x, y, 22, gold=(k % 3 == 0), sw=2.5)
        a.line(600 + math.cos(t) * 125, 330 + math.sin(t) * 125, x - math.cos(t) * 24, y - math.sin(t) * 24, w=1, op=0.4)


def microphone(a):
    a.rect(560, 160, 80, 170, sw=3, rx=40)
    for y in range(195, 310, 22):
        a.line(572, y, 628, y, w=1, op=0.6)
    a.path("M520,280 Q520,400 600,400 Q680,400 680,280", sw=3)
    a.line(600, 400, 600, 520, w=3)
    a.line(530, 520, 670, 520, w=4)
    for i, r in enumerate((180, 260, 340)):
        a.path(f"M{600 + r * 0.7},{280 - r * 0.6} A{r},{r} 0 0 1 {600 + r * 0.7},{280 + r * 0.6}", gold=(i == 0), sw=2.5, op=1 - i * 0.25)
        a.path(f"M{600 - r * 0.7},{280 - r * 0.6} A{r},{r} 0 0 0 {600 - r * 0.7},{280 + r * 0.6}", gold=(i == 0), sw=2.5, op=1 - i * 0.25)


def water_tower(a):
    a.sun(1000, 150, 40)
    a.rect(640, 150, 200, 150, sw=3, rx=10)
    a.drop(740, 225, 40, gold=True)
    for x1, x2 in ((660, 620), (820, 860)):
        a.line(x1, 300, x2, 600, w=3)
    for y in (380, 470, 560):
        a.line(628 + (y - 300) * 0, y, 852, y, w=1.5, op=0.6)
    a.tilted_panel(200, 380, 260, 110, cols=5, gold=True)
    a.line(260, 490, 260, 600, w=3)
    a.line(150, 600, 1050, 600, w=3)
    a.path("M460,450 L560,450 L560,600", sw=2, dash="8 6")
    a.rect(530, 540, 60, 60, sw=2.5)
    a.path("M560,540 L560,520 L700,520 L700,300", gold=True, sw=2.5, dash="10 6")


def borehole(a):
    a.line(100, 260, 1100, 260, w=3)
    for y, op in ((330, 0.35), (420, 0.25), (520, 0.2), (620, 0.15)):
        a.path(f"M100,{y} Q350,{y - 20} 600,{y} T1100,{y}", sw=1.5, op=op + 0.2, dash="4 8")
    a.rect(580, 260, 40, 380, sw=2.5)
    a.rect(570, 560, 60, 70, sw=0, fill=a.gold, op=0.85)
    a.text(650, 600, "SUBMERSIBLE PUMP", size=14, gold=True, op=1)
    a.path("M600,260 L600,180 L760,180 L760,210", sw=3)
    a.rect(740, 210, 40, 24, sw=2.5)
    for k in range(3):
        a.drop(760, 260 + k * 45, 12, gold=True, sw=2)
    a.tilted_panel(260, 120, 220, 90, cols=4)
    a.line(340, 210, 340, 260, w=2.5)


def irrigation_cluster(a):
    for i in range(7):
        y = 330 + i * 45
        a.path(f"M{120 + i * 30},{y} L{1080 - i * 30},{y}", sw=2, op=0.7)
        for x in range(160 + i * 30, 1060 - i * 30, 60):
            a.path(f"M{x},{y} q8,-22 0,-30 q-8,8 0,30", sw=1.5, op=0.8)
    a.path("M120,300 L1080,300", gold=True, sw=3)
    for x in range(160, 1080, 120):
        a.line(x, 300, x, 640, w=1.2, gold=True, op=0.6, dash="2 10")
    for i in range(4):
        a.person(220 + i * 250, 160, s=1, gold=(i % 2 == 0))


def checklist(a):
    a.rect(380, 120, 300, 440, sw=3, rx=8)
    a.rect(470, 100, 120, 40, sw=3, rx=6)
    for i in range(5):
        y = 200 + i * 70
        a.rect(410, y, 34, 34, sw=2.5, gold=(i < 3))
        if i < 3:
            a.path(f"M416,{y + 18} l10,10 l16,-22", gold=True, sw=3)
        a.line(470, y + 17, 640, y + 17, w=2, op=0.7)
    a.path("M820,230 a50,50 0 1 0 0.1,0 M850,270 L960,500", sw=3)
    a.circle(820, 230, 18, sw=2.5)
    a.path("M940,470 l40,-10 l10,40 l-40,10 z", sw=2.5, gold=True)


def impact_hero(a):
    a.sun(240, 190, 60)
    a.drop(600, 300, 150, gold=True)
    a.path("M520,330 Q600,250 680,330", sw=2, op=0.6)
    for i in range(5):
        x = 820 + i * 60
        a.line(x, 560, x, 420 + (i % 2) * 30, w=2.5)
        a.path(f"M{x},{470} q24,-20 34,-40 M{x},{500} q-24,-20 -34,-40", sw=2)
    a.line(120, 560, 1080, 560, w=3)
    for i in range(6):
        a.path(f"M{140 + i * 50},560 q10,-40 0,-60 q-10,20 0,60", sw=2, op=0.7)


def water_meter(a):
    a.circle(600, 330, 210, sw=3)
    a.circle(600, 330, 10, gold=True, fill=a.gold)
    for k in range(0, 13):
        t = math.pi * (0.85 + k * 1.3 / 12)
        a.line(600 + math.cos(t) * 180, 330 + math.sin(t) * 180, 600 + math.cos(t) * (165 if k % 3 else 150), 330 + math.sin(t) * (165 if k % 3 else 150), w=2.5)
    t = math.pi * (0.85 + 1.3 * 0.72)
    a.line(600, 330, 600 + math.cos(t) * 150, 330 + math.sin(t) * 150, w=4, gold=True)
    a.text(600, 450, "UPTIME", size=20, anchor="middle", op=0.9)
    a.drop(600, 250, 28, gold=True)
    a.path("M160,330 L390,330 M810,330 L1040,330", sw=6, op=0.5)


def sprinkler_field(a):
    a.path("M100,560 L1100,560", sw=3)
    for cx in (300, 600, 900):
        a.line(cx, 560, cx, 460, w=3)
        a.circle(cx, 455, 8, gold=True, fill=a.gold)
        for r in (90, 140, 190):
            a.path(f"M{cx - r},{455 + r * 0.1} A{r},{r * 0.8} 0 0 1 {cx + r},{455 + r * 0.1}", gold=True, sw=2, op=0.9 - r / 400, dash="3 9")
    for x in range(130, 1080, 46):
        a.path(f"M{x},560 q10,-30 0,-46 q-10,16 0,46", sw=1.5, op=0.7)
    a.person(160, 240, s=1.2, gold=True)
    a.person(1040, 240, s=1.2)


def report_chart(a):
    a.line(160, 560, 1040, 560, w=3)
    a.line(160, 560, 160, 150, w=3)
    pts = [(160, 520), (330, 470), (500, 430), (670, 340), (840, 300), (1010, 220)]
    a.path("M" + " L".join(f"{x},{y}" for x, y in pts), gold=True, sw=4)
    for x, y in pts:
        a.circle(x, y, 8, gold=True, fill=a.bg0)
    for x, lab in ((160, "BASELINE"), (500, "COMMISSION"), (840, "6 MO"), (1010, "12 MO")):
        a.line(x, 560, x, 575, w=2)
        a.text(x, 605, lab, size=14, anchor="middle")
    for y in (250, 350, 450):
        a.line(160, y, 1040, y, w=1, op=0.25, dash="4 6")


def ci_building(a):
    a.rect(260, 260, 680, 320, sw=3)
    for r in range(3):
        for c in range(8):
            a.rect(300 + c * 80, 300 + r * 80, 50, 46, sw=1.5, op=0.7)
    for i in range(5):
        a.tilted_panel(290 + i * 128, 190, 100, 60, skew=24, cols=3, gold=True)
    a.line(150, 580, 1050, 580, w=3)
    a.rect(980, 440, 70, 140, sw=2.5)
    a.text(1015, 430, "BESS", size=14, anchor="middle", gold=True, op=1)


def smart_home(a):
    a.house(330, 180, 420, 380)
    a.tilted_panel(400, 210, 180, 60, skew=30, cols=4, gold=True)
    a.battery(820, 380, 90, 160, 0.6)
    a.arrow(760, 470, 812, 470)
    a.sun(980, 160, 40)
    a.line(150, 560, 1050, 560, w=3)


def container_unit(a):
    a.rect(330, 320, 540, 230, sw=3)
    for x in range(350, 860, 30):
        a.line(x, 330, x, 540, w=1, op=0.5)
    a.tilted_panel(150, 250, 180, 70, skew=-40, cols=4, gold=True)
    a.tilted_panel(870, 250, 180, 70, skew=40, cols=4, gold=True)
    a.path("M330,320 L230,250 M870,320 L990,250", sw=2)
    for x in (380, 800):
        a.circle(x, 570, 20, sw=2.5)
    a.line(150, 590, 1050, 590, w=3)
    a.text(600, 450, "20 FT UNIT", size=22, anchor="middle", op=0.9)


def flat_map_arc(a):
    for r in range(9):
        for c in range(22):
            x, y = 130 + c * 44, 150 + r * 44
            inside = (c < 8 and 1 <= r <= 6 and not (c < 2 and r > 4)) or (11 <= c <= 15 and 2 <= r <= 8) or (16 <= c <= 21 and r <= 4)
            if inside:
                a.circle(x, y, 5, sw=0, fill=a.ink, op=0.5)
    a.circle(350, 240, 12, gold=True, fill=a.gold)
    a.circle(640, 420, 12, gold=True, fill=a.gold)
    a.path("M350,240 Q500,60 640,420", gold=True, sw=3.5, dash="14 8")


def data_room(a):
    a.path("M300,220 L500,220 L540,260 L900,260 L900,580 L300,580 Z", sw=3)
    for i in range(3):
        a.rect(360 + i * 30, 300 - i * 20, 340, 240, sw=2, op=0.5 + i * 0.2)
    a.rect(740, 380, 110, 90, sw=3, gold=True, rx=6)
    a.path("M765,380 L765,345 A30,30 0 0 1 825,345 L825,380", gold=True, sw=3)
    a.circle(795, 420, 10, gold=True, fill=a.gold)


def maryland_hq(a):
    blocks = [(110, 300), (200, 420), (290, 260), (380, 470), (480, 350), (580, 520), (690, 390), (790, 300), (880, 440), (980, 280)]
    for x, h in blocks:
        a.rect(x, 600 - h, 82, h, sw=2.5, gold=(x == 580))
        for wy in range(600 - h + 25, 590, 34):
            a.line(x + 14, wy, x + 68, wy, w=1, op=0.45, gold=(x == 580))
    a.line(80, 600, 1120, 600, w=3)
    a.circle(621, 40, 0)
    a.path("M621,30 a26,26 0 1 1 0.1,0 M621,82 L621,60", gold=True, sw=3)
    a.text(660, 62, "SILVER SPRING, MD", size=17, gold=True, op=1)


def news_grid(a):
    a.rect(220, 130, 760, 470, sw=3)
    a.rect(250, 160, 700, 60, sw=0, fill=a.gold, op=0.85)
    a.rect(250, 250, 330, 200, sw=2.5)
    a.path("M250,450 L360,350 L440,410 L520,330 L580,390", sw=2, gold=True)
    for i in range(9):
        a.line(610, 260 + i * 34, 950 - (i % 3) * 40, 260 + i * 34, w=2, op=0.6)
    for i in range(3):
        a.line(250, 480 + i * 30, 580, 480 + i * 30, w=2, op=0.6)


def donate_drop(a):
    a.drop(600, 300, 170, gold=True, sw=3)
    for i in range(4):
        a.path(f"M520,{470 - i * 34} a80,18 0 1 0 160,0 a80,18 0 1 0 -160,0", sw=2.5)
    a.text(600, 230, "RESTRICTED", size=16, anchor="middle", gold=True, op=1)
    a.text(600, 256, "FUND", size=16, anchor="middle", gold=True, op=1)


def climate_voice(a):
    cx, cy = 560, 340
    for i, r in enumerate((70, 140, 210, 280, 350)):
        a.circle(cx, cy, r, sw=2, gold=(i == 0), op=1 - i * 0.17, dash=None if i < 2 else "6 10")
    a.circle(cx, cy, 16, gold=True, fill=a.gold)
    a.path("M880,180 L1060,180 L1060,300 L940,300 L900,340 L905,300 L880,300 Z", sw=3)
    for i in range(3):
        a.line(905, 215 + i * 30, 1035 - i * 30, 215 + i * 30, w=2, op=0.7)


def energy_flow(a):
    a.node(220, 330, "PV ARRAY", gold=True)
    a.node(500, 330, "INVERTER")
    a.node(780, 230, "BATTERY")
    a.node(780, 430, "HOME LOADS")
    a.node(1010, 330, "MONITORING", w=180)
    a.arrow(305, 330, 410, 330)
    a.arrow(585, 310, 690, 245)
    a.arrow(585, 350, 690, 415)
    a.arrow(870, 330, 915, 330, gold=False, dash="4 6")
    a.line(780, 262, 780, 398, w=2, dash="4 6", op=0.6)


def org_flow(a):
    a.node(600, 170, "SILVER SPRING HQ", w=240, gold=True)
    for i, lab in enumerate(("DESIGN", "PROCUREMENT", "LICENSED PARTNER", "O&amp;M")):
        x = 210 + i * 260
        a.node(x, 420, lab, w=210)
        a.path(f"M600,202 L600,300 L{x},300 L{x},388", sw=2)
    a.line(210, 452, 210, 540, w=2, dash="4 6")
    a.line(990, 452, 990, 540, w=2, dash="4 6")
    a.line(210, 540, 990, 540, w=2, dash="4 6")
    a.text(600, 575, "FIELD DELIVERY BY ROLE", size=15, anchor="middle")


def procurement(a):
    for r in range(3):
        for c in range(3 - r):
            x, y = 300 + c * 150 + r * 75, 480 - r * 110
            a.rect(x, y, 140, 100, sw=2.5, gold=(r == 2))
            a.line(x, y + 50, x + 140, y + 50, w=1, op=0.5)
    a.rect(270, 580, 520, 22, sw=2.5)
    a.rect(830, 200, 220, 300, sw=2.5, rx=6)
    for i in range(5):
        a.path(f"M855,{250 + i * 48} l8,8 l14,-16", gold=True, sw=2.5)
        a.line(895, 252 + i * 48, 1020, 252 + i * 48, w=2, op=0.6)


def construction(a):
    a.line(260, 600, 260, 140, w=4)
    a.line(200, 140, 900, 140, w=4)
    for x in range(260, 900, 40):
        a.line(x, 140, x + 20, 170, w=1.5, op=0.6)
    a.line(260, 170, 900, 170, w=2)
    a.line(260, 140, 330, 80, w=3)
    a.line(330, 80, 860, 140, w=1.5, op=0.6)
    a.line(760, 170, 760, 330, w=2, gold=True, dash="6 6")
    a.tilted_panel(670, 330, 180, 60, skew=20, cols=4, gold=True)
    for i in range(4):
        a.line(520 + i * 120, 600, 560 + i * 120, 470, w=2.5)
    a.line(500, 470, 1000, 470, w=3)
    a.line(150, 600, 1080, 600, w=3)


def capital_stack(a):
    layers = [("SENIOR DEBT", 150), ("BLENDED / CONCESSIONAL", 110), ("MEZZANINE", 80), ("EQUITY", 70)]
    y = 590
    for i, (lab, h) in enumerate(layers):
        y -= h
        a.rect(330, y, 540, h - 8, sw=2.5, gold=(i == 3), fill=(a.gold if i == 3 else "none"), op=0.9 if i == 3 else 1)
        a.text(600, y + h / 2, lab, size=16, anchor="middle", op=1 if i != 3 else 1)
    a.arrow(960, 560, 960, 200)
    a.text(985, 380, "RISK", size=15)


def load_profile(a):
    a.line(150, 560, 1050, 560, w=3)
    a.line(150, 560, 150, 160, w=3)
    pts = []
    for i in range(25):
        x = 150 + i * 37.5
        y = 520 - 220 * math.exp(-((i - 13) ** 2) / 18) - 60 * math.exp(-((i - 20) ** 2) / 4)
        pts.append((x, y))
    a.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), sw=3.5)
    a.path("M" + " L".join(f"{x:.1f},{y + 60:.1f}" for x, y in pts), gold=True, sw=2.5, dash="8 6")
    a.circle(760, 330, 80, sw=3, gold=True)
    a.line(818, 388, 900, 470, w=6, gold=True)
    for i, lab in enumerate(("00", "06", "12", "18", "24")):
        a.text(150 + i * 225, 590, lab, size=14, anchor="middle")


ARTS = [
    ("smart-solar-storage", "slate", "Smart solar and storage", solar_storage),
    ("us-ghana-globe", "night", "Maryland to Ghana", globe_routes),
    ("capital-water-voice", "slate", "Capital, water, voice", capital_water_voice),
    ("forum-podium", "night", "Stakeholder forum", forum_hero),
    ("silver-spring-calendar", "slate", "Silver Spring forum", silver_spring_calendar),
    ("roundtable", "field", "Resilience roundtable", roundtable),
    ("speaking-briefings", "night", "Speaking and briefings", microphone),
    ("solar-water-tower", "field", "Solar water system", water_tower),
    ("borehole-section", "slate", "Borehole cross-section", borehole),
    ("irrigation-cluster", "field", "Women-led irrigation", irrigation_cluster),
    ("training-verification", "clay", "Training and verification", checklist),
    ("water-crops-hero", "field", "Water and productive use", impact_hero),
    ("water-uptime-meter", "night", "Water uptime", water_meter),
    ("sprinkler-field", "clay", "Irrigated acreage", sprinkler_field),
    ("impact-report-chart", "slate", "Reporting calendar", report_chart),
    ("ci-rooftop-building", "slate", "Smart C&amp;I", ci_building),
    ("smart-home-elevation", "clay", "Smart Home", smart_home),
    ("rapid-energy-container", "night", "Rapid Energy Unit", container_unit),
    ("diaspora-map-arc", "slate", "Diaspora energy service", flat_map_arc),
    ("data-room", "night", "Data room access", data_room),
    ("maryland-skyline", "slate", "U.S. headquarters", maryland_hq),
    ("news-layout", "clay", "News and insights", news_grid),
    ("donate-restricted-fund", "field", "Restricted giving", donate_drop),
    ("climate-voice-broadcast", "night", "Climate voice", climate_voice),
    ("home-energy-flow", "slate", "Energy flow", energy_flow),
    ("hq-field-roles", "clay", "Roles and delivery", org_flow),
    ("procurement-pallets", "slate", "Procurement", procurement),
    ("construction-crane", "night", "Construction management", construction),
    ("capital-stack", "slate", "Project finance", capital_stack),
    ("load-profile", "clay", "Energy consulting", load_profile),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, (slug, pal, cap, fn) in enumerate(ARTS, 1):
        art = Art(pal)
        fn(art)
        with open(os.path.join(OUT, slug + ".svg"), "w", encoding="utf-8") as f:
            f.write(art.render(i, cap))
    print(f"wrote {len(ARTS)} files to {os.path.normpath(OUT)}")
