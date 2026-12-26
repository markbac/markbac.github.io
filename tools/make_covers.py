"""Draw the front and rear covers of the Vitruvian Trilogy at print size.

Usage: python tools/make_covers.py [folder for the working files]

Each cover is one HTML page with an SVG picture, which Chrome turns into a picture of 2400 x 3600 pixels:
6 x 9 inches at 400 dots per inch. The files go to content/<book>/images/: front-cover.jpg and rear-cover.jpg.
Each book's index.md must show both pictures, because the PDF can only use pictures that its pages use.
The font is Bahnschrift, which comes with Windows. Needs Pillow.
"""
import math
import os
import pathlib
import random
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")

BOOKS = {
    "firmitas": dict(
        title="FIRMITAS", number="Book I", sub="A Framework for Sustainable Engineering Delivery",
        foot=("Designing the Systems", "That Make Delivery Possible"),
        bg=("#16407c", "#0a2149", "#050f24"), outer=("#1a5cb4", "#0b2a5e"), mid="#1450a3", edge="#6fa8ea",
        line="#9cc4f2", soft="#7fb0ea", ink="#1553a4",
        hook="Can we keep our promises?",
        blurb=["The date was agreed before anybody had looked at the work. The warnings were written down, and nobody "
               "acted on them. When it went wrong, the team got the blame.",
               "It happens to good people, in good organisations, again and again. This book explains why, and shows "
               "what to change so that it stops."],
        points=["Give estimates that are honest, and still welcome", "Turn a list of risks into decisions",
                "Say no to a bad date, and offer a better one", "Clear the way for the people who do the work"]),
    "utilitas": dict(
        title="UTILITAS", number="Book II", sub="A Framework for Engineering Value and Economics",
        foot=("Building What Matters", "and Making It Pay"),
        bg=("#15505c", "#0a2b33", "#041418"), outer=("#1f7280", "#0b323b"), mid="#175f6d", edge="#6fc0cc",
        line="#a3d7df", soft="#7cc3cf", ink="#17606d",
        hook="Is it worth doing?",
        blurb=["It was on time. It was on budget. It passed every test. And nobody wanted it.",
               "You can do everything right and still make the wrong thing. This book is about finding out what people "
               "need, what it will really cost, and when it is good enough to stop."],
        points=["Find out what people need, before you build it", "Count the whole cost, and not only the price",
                "Know what it costs to be late", "Stop things early, without blame"]),
    "venustas": dict(
        title="VENUSTAS", number="Book III", sub="A Framework for Architectural Coherence and Craft",
        foot=("Designing Systems and Cultures", "That Endure"),
        bg=("#453a63", "#1d1a33", "#0b0a16"), outer=("#6a548c", "#2a2240"), mid="#57437a", edge="#b7a0dc",
        line="#cfc1e8", soft="#b3a0d8", ink="#523f75",
        hook="Can we keep it going?",
        blurb=["It was a success. Then every change took a little longer than the last, until one day a small request "
               "needed half a year. Nobody had done anything stupid.",
               "Good things become tangled one sensible step at a time. This book is about keeping them clear, so that "
               "other people can understand them, change them and look after them."],
        points=["Make things that are easy to use and easy to change", "Say yes to customers without a pile of exceptions",
                "Tidy where it hurts, and leave the rest alone", "Build a place where people can do good work"]),
}
TRILOGY = [("firmitas", "Firmitas", "solid", "Can we keep our promises?"),
           ("utilitas", "Utilitas", "useful", "Is it worth doing?"),
           ("venustas", "Venustas", "beautiful", "Can we keep it going?")]
ORANGE = "#ff8a1f"


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def sector(cx, cy, r1, r2, a, b):
    """The outline of a slice of a ring, from angle a to angle b."""
    (x1, y1), (x2, y2) = polar(cx, cy, r2, a), polar(cx, cy, r2, b)
    (x3, y3), (x4, y4) = polar(cx, cy, r1, b), polar(cx, cy, r1, a)
    big = int(b - a > 180)
    return (f"M{x1:.1f} {y1:.1f}A{r2} {r2} 0 {big} 1 {x2:.1f} {y2:.1f}"
            f"L{x3:.1f} {y3:.1f}A{r1} {r1} 0 {big} 0 {x4:.1f} {y4:.1f}Z")


def squircle(cx, cy, a, b, n=3.4):
    pts = []
    for i in range(121):
        t = 2 * math.pi * i / 120
        c, s = math.cos(t), math.sin(t)
        pts.append(f"{cx + a * math.copysign(abs(c) ** (2 / n), c):.1f} {cy + b * math.copysign(abs(s) ** (2 / n), s):.1f}")
    return "M" + "L".join(pts) + "Z"


def backdrop(p):
    """The blueprint: a grid, circuit tracks and small parts. The same seed gives every book the same drawing."""
    rnd = random.Random(7)
    o = ['<rect width="1024" height="1536" fill="url(#bg)"/>', '<rect width="1024" height="1536" fill="url(#dots)"/>']
    for x in range(45, 1024, 67):
        o.append(f'<path d="M{x} 0V1536" stroke="{p["line"]}" stroke-width=".8" opacity="{rnd.choice((.10, .16, .24))}"/>')
    for y in range(18, 1536, 69):
        o.append(f'<path d="M0 {y}H1024" stroke="{p["line"]}" stroke-width=".8" opacity="{rnd.choice((.08, .13, .22))}"/>')

    def track(d, w=1.5, op=.7, dash=""):
        o.append(f'<path d="{d}" fill="none" stroke="{p["line"]}" stroke-width="{w}" opacity="{op}" '
                 f'stroke-dasharray="{dash}"/>')

    def dot(x, y, r=4.5, fill="#fff", op=1):
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" opacity="{op}"/>')

    def sq(x, y, s=8, fill=None, op=.95):
        o.append(f'<rect x="{x - s / 2}" y="{y - s / 2}" width="{s}" height="{s}" fill="{fill or p["line"]}" opacity="{op}"/>')

    for m in (0, 1):                      # the left side, then its mirror image with small differences
        X = (lambda v: 1024 - v) if m else (lambda v: v)
        track(f"M{X(0)} 359H{X(362)}L{X(430)} 371H{X(512)}", 1.6, .8)
        track(f"M{X(0)} 398H{X(177)}L{X(265)} 491", 1.6, .85)
        track(f"M{X(0)} 383H{X(200)}L{X(245)} 430H{X(260)}", 1.2, .55)
        track(f"M{X(0)} 452H{X(134)}L{X(164)} 481", 1.4, .8)
        track(f"M{X(0)} 617H{X(159)}L{X(236)} 508", 1.6, .8)
        track(f"M{X(0)} 820H{X(38)}L{X(62)} 850H{X(124)}L{X(140)} 894", 1.3, .6)
        track(f"M{X(0)} 905H{X(121)}M{X(92)} 648V905M{X(92)} 942V1138", 1.3, .55)
        track(f"M{X(0)} 1053H{X(233)}", 1.6, .8)
        track(f"M{X(0)} 1165H{X(91)}L{X(110)} 1184H{X(216)}", 1.4, .7)
        track(f"M{X(0)} 1138H{X(291)}V1205", 1.3, .6)
        track(f"M{X(121)} 545V617M{X(164)} 500V562", 1.2, .6)
        track(f"M{X(238)} 1140V1536M{X(45)} 860V1260", 1, .35)
        for x, y in ((265, 491), (121, 617), (233, 1053), (238, 1138), (164, 562)):
            dot(X(x), y)
        for x, y in ((130, 398), (121, 905), (92, 648), (45, 590), (291, 1138), (238, 1205), (45, 1260), (110, 1053)):
            sq(X(x), y, 8 if x != 45 else 6)
        for i in range(12):
            sq(X(130 + 6.6 * i), 1120, 4.6, op=.5)
        for i in range(14):
            o.append(f'<circle cx="{X(8 + 7.4 * i)}" cy="{427 if not m else 443}" r="1.8" fill="{p["line"]}" opacity=".6"/>')
        dot(X(92), 720, 11, p["line"], .5)
        dot(X(141), 1003, 11, p["edge"], .75)
        gx, gy = ((164, 481) if not m else (900, 1132))
        for r, f, op in ((21, p["line"], .55), (14, p["bg"][1], .9), (9, p["line"], .9)):
            dot(gx, gy, r, f, op)
        ox, oy = ((260, 428) if not m else (895, 509))
        o.append(f'<circle cx="{ox}" cy="{oy}" r="40" fill="url(#spark)" opacity=".75"/>')
        track(f"M{ox} {oy}V{oy - 48 if not m else oy + 108}", 1.4, .7)
        dot(ox, oy, 5 if not m else 10.5, ORANGE)
    track("M900 1010V1132", 1.4, .7)
    o.append(f'<path d="M900 998l11 10-11 10-11-10z" fill="{p["line"]}"/>')
    return "\n".join(o)


def emblem(p, cx=512, cy=788):
    o = [f'<circle cx="{cx}" cy="{cy}" r="620" fill="url(#halo)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="400" fill="none" stroke="{p["line"]}" stroke-width="1.6" stroke-dasharray="11 8" opacity=".6"/>',
         f'<circle cx="{cx}" cy="{cy}" r="386" fill="none" stroke="{p["line"]}" stroke-width="1" opacity=".5"/>',
         f'<path d="M0 {cy}H1024" stroke="#fff" stroke-width="2.6" opacity=".9"/>',
         f'<circle cx="{cx}" cy="{cy + 14}" r="366" fill="#000" opacity=".45" filter="url(#blur)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="364" fill="url(#outer)" stroke="{p["edge"]}" stroke-width="3.5"/>',
         f'<path d="{sector(cx, cy, 270, 362, 222, 318)}" fill="{p["outer"][0]}" opacity=".75"/>',
         f'<circle cx="{cx}" cy="{cy}" r="299" fill="none" stroke="{p["edge"]}" stroke-width="2" stroke-dasharray="13 9" opacity=".7"/>',
         f'<circle cx="{cx}" cy="{cy + 9}" r="272" fill="#000" opacity=".5" filter="url(#blur)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="270" fill="{p["mid"]}" stroke="#fff" stroke-width="3.5"/>',
         f'<path d="{sector(cx, cy, 120, 268, 165, 375)}" fill="url(#silver)"/>']
    for a, b, r1, r2, f, op in ((165, 205, 150, 196, p["mid"], .75), (335, 375, 150, 196, p["mid"], .75),
                                (165, 212, 226, 268, p["mid"], .28), (328, 375, 226, 268, p["mid"], .28),
                                (70, 110, 150, 196, "#fff", .55), (110, 165, 150, 196, "#fff", .14),
                                (15, 70, 150, 196, "#fff", .14)):
        o.append(f'<path d="{sector(cx, cy, r1, r2, a, b)}" fill="{f}" opacity="{op}" stroke="#fff" stroke-opacity=".5"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="236" fill="none" stroke="{p["line"]}" stroke-width="1.5" stroke-dasharray="9 7" opacity=".65"/>')
    for a in (45, 135, 225, 315):         # the spokes
        (x1, y1), (x2, y2) = polar(cx, cy, 384 if a < 180 else 300, a), polar(cx, cy, 186, a)
        c = "#fff" if a < 180 else p["ink"]
        o.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="3"/>')
        o.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="5.5" fill="{p["line"]}"/><circle cx="{x2:.1f}" cy="{y2:.1f}" r="6" fill="{c}"/>')
    core = squircle(cx, cy, 158, 134)
    o += [f'<path d="{core}" fill="{p["bg"][2]}" stroke="#fff" stroke-width="3.5"/>',
          f'<path d="{squircle(cx, cy, 146, 122)}" fill="none" stroke="{p["line"]}" stroke-width="1.3" stroke-dasharray="7 6" opacity=".6"/>',
          f'<g clip-path="url(#core)"><circle cx="{cx}" cy="{cy}" r="190" fill="url(#glow)"/>']
    for i in range(72):
        (x1, y1), (x2, y2) = polar(cx, cy, 60, i * 5), polar(cx, cy, 128 - 14 * (i % 3), i * 5)
        o.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{ORANGE}" stroke-width="1" opacity=".4"/>')
    o += ["</g>",
          f'<path d="M{cx} 402V{cy - 362}M{cx} {cy - 270}V{cy - 246}M{cx} {cy + 58}V1190M{cx - 158} {cy}H{cx - 82}M{cx + 158} {cy}H{cx + 82}" stroke="#fff" stroke-width="2.6"/>',
          f'<rect x="{cx - 102}" y="{cy - 82}" width="204" height="164" fill="none" stroke="#fff" stroke-width="2" opacity=".75"/>',
          f'<rect x="{cx - 82}" y="{cy - 59}" width="164" height="118" rx="3" fill="{ORANGE}" filter="url(#blur)" opacity=".9"/>',
          f'<rect x="{cx - 80}" y="{cy - 57}" width="160" height="114" rx="3" fill="url(#hot)" stroke="#ffd9a0" stroke-width="3.5"/>']
    for x, y in ((cx - 158, cy), (cx + 158, cy), (cx, cy + 134)):
        o.append(f'<rect x="{x - 9.5}" y="{y - 9.5}" width="19" height="19" rx="2" fill="#fff"/>')
    for x, y in ((cx - 84, cy), (cx + 84, cy), (cx, cy + 62)):
        o.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{ORANGE}"/>')
    for x, r, f in ((90, 15.5, ORANGE), (934, 17, ORANGE), (188, 8, "#fff"), (873, 10, "#fff")):
        o.append(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="{f}"/>')
    o += [f'<path d="M{cx - 10} 353h20l-10 15z" fill="#fff"/><path d="M{cx} 365V402" stroke="#fff" stroke-width="2.6"/>',
          f'<rect x="{cx - 8}" y="1186" width="16" height="10" fill="#fff"/><circle cx="{cx}" cy="1152" r="5" fill="#fff"/>',
          f'<circle cx="{cx}" cy="{cy - 244}" r="5" fill="{p["ink"]}"/>',
          f'<path id="a1" d="M{polar(cx, cy, 306, 200)[0]:.1f} {polar(cx, cy, 306, 200)[1]:.1f}A306 306 0 0 1 {polar(cx, cy, 306, 340)[0]:.1f} {polar(cx, cy, 306, 340)[1]:.1f}" fill="none"/>',
          f'<path id="a2" d="M{polar(cx, cy, 192, 190)[0]:.1f} {polar(cx, cy, 192, 190)[1]:.1f}A192 192 0 0 1 {polar(cx, cy, 192, 350)[0]:.1f} {polar(cx, cy, 192, 350)[1]:.1f}" fill="none"/>',
          '<text font-size="44" font-weight="700" fill="#fff" letter-spacing="5"><textPath href="#a1" startOffset="50%" text-anchor="middle">PHILOSOPHY</textPath></text>',
          f'<text font-size="38" font-weight="700" fill="{p["ink"]}" letter-spacing="3"><textPath href="#a2" startOffset="50%" text-anchor="middle">FRAMEWORK</textPath></text>',
          f'<text x="{cx}" y="{cy + 10.5}" font-size="29" font-weight="700" fill="#fff" text-anchor="middle" letter-spacing="1.5">PROCESS</text>']
    return "\n".join(o)


def defs(p):
    a, b, c = p["bg"]
    return f'''<defs>
<radialGradient id="bg" cx=".5" cy=".5" r=".78"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>
<radialGradient id="halo"><stop offset=".5" stop-color="{p["edge"]}" stop-opacity=".22"/><stop offset="1" stop-color="{p["edge"]}" stop-opacity="0"/></radialGradient>
<linearGradient id="outer" x2="0" y2="1"><stop offset="0" stop-color="{p["outer"][0]}"/><stop offset=".55" stop-color="{p["outer"][1]}"/><stop offset="1" stop-color="{p["bg"][1]}"/></linearGradient>
<linearGradient id="silver" x2="0" y2="1"><stop offset="0" stop-color="#f7f9fc"/><stop offset="1" stop-color="#b9c4d4"/></linearGradient>
<radialGradient id="hot"><stop offset="0" stop-color="#ffa52e"/><stop offset="1" stop-color="#f4560a"/></radialGradient>
<radialGradient id="glow"><stop offset=".25" stop-color="#ff7a18" stop-opacity=".95"/><stop offset=".85" stop-color="#ff5a00" stop-opacity="0"/></radialGradient>
<radialGradient id="spark"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".9"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></radialGradient>
<linearGradient id="rule"><stop offset="0" stop-color="{p["edge"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["edge"]}"/><stop offset="1" stop-color="{p["edge"]}" stop-opacity="0"/></linearGradient>
<pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="{p["line"]}" opacity=".16"/></pattern>
<filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="15"/></filter>
<clipPath id="core"><path d="{squircle(512, 788, 156, 132)}"/></clipPath>
</defs>'''


def page(inner, html=""):
    return f'''<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box}}html,body{{margin:0;background:#000}}
body{{width:1024px;height:1536px;position:relative;overflow:hidden;font-family:Bahnschrift,"DIN Alternate",sans-serif}}
svg{{position:absolute;inset:0;font-family:Bahnschrift,"DIN Alternate",sans-serif}}
.back{{position:absolute;left:112px;right:112px;top:140px;color:#fff}}
.back h1{{font-size:62px;line-height:1.12;margin:0 0 34px;font-weight:700}}
.back p{{font-size:29px;line-height:1.46;margin:0 0 24px;color:#eef4fb}}
.back ul{{list-style:none;margin:36px 0 0;padding:0}}
.back li{{font-size:28px;line-height:1.35;margin:0 0 17px;padding-left:40px;position:relative}}
.back li::before{{content:"";position:absolute;left:2px;top:9px;width:17px;height:17px;background:{ORANGE};border-radius:3px}}
.set{{position:absolute;left:112px;right:112px;top:1008px;color:#fff}}
.set h2{{font-size:25px;letter-spacing:3px;margin:0 0 18px;font-weight:600;text-transform:uppercase}}
.row{{display:flex;font-size:27px;padding:13px 20px;border-left:6px solid;margin-bottom:9px;background:rgba(255,255,255,.06)}}
.row b{{width:170px}}.row i{{font-style:normal;width:170px;opacity:.8}}
.row.on{{background:rgba(255,255,255,.2)}}
.end{{position:absolute;left:112px;right:112px;top:1335px;display:flex;justify-content:space-between;color:#fff;font-size:23px;line-height:1.5}}
.end strong{{font-size:29px}}.end div:last-child{{text-align:right;opacity:.85}}
</style><body>{inner}{html}</body>'''


def front(p):
    size = 128
    art = f'''<svg viewBox="0 0 1024 1536" width="1024" height="1536">{defs(p)}{backdrop(p)}
<rect y="60" width="1024" height="262" fill="{p["bg"][2]}" opacity=".38" filter="url(#blur)"/>
<rect y="1215" width="1024" height="140" fill="{p["bg"][2]}" opacity=".35" filter="url(#blur)"/>
{emblem(p)}
<text x="512" y="203" font-size="{size}" font-weight="700" fill="#fff" text-anchor="middle" letter-spacing="3">{p["title"]}</text>
<rect x="110" y="230" width="804" height="3" fill="url(#rule)"/>
<text x="512" y="290" font-size="36" fill="{p["soft"]}" text-anchor="middle" textLength="790">{p["sub"]}</text>
<text x="512" y="1272" font-size="41" font-weight="600" fill="#fff" text-anchor="middle">{p["foot"][0]}</text>
<text x="512" y="1326" font-size="41" font-weight="600" fill="#fff" text-anchor="middle">{p["foot"][1]}</text></svg>'''
    return page(art)


def rear(key, p):
    art = f'''<svg viewBox="0 0 1024 1536" width="1024" height="1536">{defs(p)}{backdrop(p)}
<rect width="1024" height="1536" fill="{p["bg"][2]}" opacity=".5"/>
<rect x="64" y="92" width="896" height="1352" rx="10" fill="{p["bg"][2]}" opacity=".72" stroke="{p["edge"]}" stroke-width="2" stroke-opacity=".9"/>
<rect x="112" y="972" width="800" height="2" fill="{p["edge"]}" opacity=".5"/></svg>'''
    rows = "".join(f'<div class="row{" on" if k == key else ""}" style="border-color:{BOOKS[k]["edge"]}"><b>{n}</b><i>{m}</i><span>{q}</span></div>'
                   for k, n, m, q in TRILOGY)
    html = (f'<div class="back"><h1>{p["hook"]}</h1>' + "".join(f"<p>{t}</p>" for t in p["blurb"]) +
            "<ul>" + "".join(f"<li>{t}</li>" for t in p["points"]) + "</ul></div>"
            f'<div class="set"><h2>The Vitruvian Trilogy</h2>{rows}</div>'
            f'<div class="end"><div><strong>Mark Bacon</strong><br>markbac.github.io</div>'
            f'<div>{p["number"]} of the Vitruvian Trilogy<br>CC BY-NC-ND 4.0</div></div>')
    return page(art, html)


def main():
    work = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()).resolve()
    for key, p in BOOKS.items():
        for side, text in (("front", front(p)), ("rear", rear(key, p))):
            src = work / f"{key}-{side}.html"
            src.write_text(text, encoding="utf-8")
            shot = work / f"{key}-{side}.png"
            # The size in CSS pixels times this scale is 2400 x 3600.
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                            f"--user-data-dir={work / 'chrome'}", "--window-size=1024,1536",
                            "--force-device-scale-factor=2.34375", f"--screenshot={shot}", src.as_uri()],
                           check=True, capture_output=True, timeout=120)
            images = ROOT / "content" / key / "images"
            picture = Image.open(shot).convert("RGB")
            assert picture.size == (2400, 3600), picture.size
            picture.save(images / f"{side}-cover.jpg", quality=93, subsampling=0, optimize=True, dpi=(400, 400))


if __name__ == "__main__":
    main()
