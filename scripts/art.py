"""Self-contained SVG artwork. Each file works as a GitHub Markdown image."""

from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = b64encode((ASSETS / "space-grotesk.woff2").read_bytes()).decode()
INK, SURFACE, LINE = "#0b0c13", "#11121b", "#2a2b36"
WHITE, MUTED = "#fff8eb", "#b1b2c3"
RED, BLUE, GOLD = "#ff5147", "#9eaaff", "#ffcb65"
RAMP = ("#292a37", "#79283b", "#c63340", "#ff5042", "#ff9e66", "#ffda87")

CSS = """
text{font-family:Space,Arial,sans-serif;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:no-preference) {
 .silk{animation:swing 7s ease-in-out infinite;transform-origin:top center;transform-box:fill-box}
 .spark{animation:glint 3.5s ease-in-out infinite;transform-origin:center;transform-box:fill-box}
 .wave{animation:wave .55s ease-out backwards}
 .grow{animation:grow .7s cubic-bezier(.2,.85,.3,1) backwards;transform-box:fill-box;transform-origin:bottom}
 @keyframes swing{0%,100%{transform:translateY(0)}22%{transform:translateY(11px)}40%{transform:translateY(8px)}70%{transform:translateY(-6px)}}
 @keyframes glint{0%,28%,64%,100%{opacity:1}46%{opacity:.3;transform:scale(.7)}}
 @keyframes wave{from{opacity:.16}to{opacity:1}}
 @keyframes grow{from{transform:scaleY(.05)}to{transform:scaleY(1)}}
}
"""


def svg(w, h, title, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
    viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<title>{escape(title)}</title>
<style>
@font-face{{font-family:Space;src:url(data:font/woff2;base64,{FONT}) format("woff2");font-weight:400 700}}
{CSS}</style>
{body}
</svg>
"""


def text(x, y, label, size, weight=500, color=WHITE, tracking=0, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{tracking}" text-anchor="{anchor}" fill="{color}">{escape(str(label))}</text>\n')


def panel(w, h, color=SURFACE, x=0):
    stroke = LINE if color in (INK, SURFACE) else color
    return (f'<rect x="{x+.5}" y=".5" width="{w-1}" height="{h-1}" rx="19" '
            f'fill="{color}" stroke="{stroke}"/>\n')


def arrow(x, y, size=16, color=INK):
    return (f'<path transform="translate({x} {y}) scale({size/16})" d="M1 15 15 1M2 1H15V14" '
            f'stroke="{color}" fill="none" stroke-width="2.4"/>')


def pixel(x, y, unit, rows, palette, style=""):
    paths = {key: [] for key in palette}
    for j, row in enumerate(rows):
        for i, char in enumerate(row):
            if char != ".":
                paths[char].append(f"M{i} {j}h1v1h-1z")
    shapes = "".join(f'<path fill="{palette[k]}" d="{"".join(p)}"/>' for k, p in paths.items())
    return f'<g transform="translate({x} {y}) scale({unit})"><g {style}>{shapes}</g></g>'


def sparkle(x, y, unit, color, delay):
    return pixel(x, y, unit, ["..x..", "..x..", "xxxxx", "..x..", "..x.."],
                 {"x": color}, f'class="spark" style="animation-delay:-{delay}s"')


def spider(x, y, unit):
    sprite = [
        "....rrrrr....",
        ".r.rrrrrrr.r.",
        ".rrrrrrrrrrr.",
        "...rrrrrrr...",
        "rrrrrrrrrrrrr",
        "r.rrwwrwwrr.r",
        ".rrrwwrwwrrr.",
        ".r.rrrrrrr.r.",
        "...r.rrr.r...",
        "..rr.....rr..",
        "..r.......r..",
    ]
    return (f'<g class="silk"><path stroke="#888a9e" stroke-width="1.5" d="M{x} -30V{y+1}"/>'
            + pixel(x - unit * 6.5, y, unit, sprite, {"r": RED, "w": WHITE}) + "</g>")


def hero(small):
    w, h = (560, 385) if small else (900, 410)
    photo = 255 if small else 405
    x, y = w-photo, 0 if small else h-photo
    avatar = b64encode((ASSETS / "avatar.png").read_bytes()).decode()
    # Use the original GitHub avatar and soften the join with the header background.
    fade = ('<linearGradient id="bottom" x2="0" y2="1"><stop offset=".70" stop-color="white"/>'
            '<stop offset=".96" stop-color="black"/></linearGradient>' if small else "")
    vertical = 'url(#bottom)' if small else 'white'
    body = panel(w, h, INK) + f"""
<defs>
 <clipPath id="frame"><rect width="{w}" height="{h}" rx="19"/></clipPath>
 <linearGradient id="left"><stop stop-color="black"/><stop offset=".21" stop-color="white"/></linearGradient>
 {fade}
 <mask id="portrait"><rect x="{x}" y="{y}" width="{photo}" height="{photo}" fill="url(#left)"/></mask>
 <mask id="base"><rect x="{x}" y="{y}" width="{photo}" height="{photo}" fill="{vertical}"/></mask>
</defs>
<g clip-path="url(#frame)">
 <g mask="url(#base)"><image x="{x}" y="{y}" width="{photo}" height="{photo}" mask="url(#portrait)" xlink:href="data:image/png;base64,{avatar}"/></g>
"""
    if small:
        body += spider(232, 52, 3) + sparkle(291, 139, 3, GOLD, 0)
        body += text(26, 46, "@thespiderdev", 22, 600, MUTED, -.6)
        body += text(23, 138, "Om", 77, 700, WHITE, -5)
        body += text(23, 209, "Gawande", 65, 700, WHITE, -3.3)
        body += text(26, 267, "Full-stack engineer in Pune, India.", 25, 500, WHITE, -.8)
        body += text(26, 300, "I build with Next.js and React Native.", 25, 500, WHITE, -.8)
        body += text(26, 355, "thespider.dev", 24, 700, RED, -.7) + arrow(189, 337, 17, RED)
    else:
        body += spider(392, 68, 4)
        body += sparkle(502, 101, 4, GOLD, 1.3) + sparkle(833, 80, 3, RED, 0)
        body += sparkle(525, 264, 3, WHITE, 2.4) + sparkle(478, 124, 2, WHITE, .6)
        body += text(44, 54, "@thespiderdev", 19, 600, MUTED, -.5)
        body += text(39, 157, "Om", 105, 700, WHITE, -5.5)
        body += text(39, 246, "Gawande", 100, 700, WHITE, -5)
        body += text(45, 299, "Full-stack engineer in Pune, India.", 22, 500, WHITE, -.6)
        body += text(45, 328, "I build with Next.js and React Native.", 22, 500, WHITE, -.6)
        body += text(45, 380, "thespider.dev", 19, 700, RED, -.4) + arrow(177, 366, 14, RED)
    body += "</g>"
    return svg(w, h+12, "Om Gawande · @thespiderdev · Full-stack engineer", body)
