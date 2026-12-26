"""Self-contained SVG artwork. Each file works as a GitHub Markdown image."""

from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = b64encode((ASSETS / "space-grotesk.woff2").read_bytes()).decode()
INK, SURFACE, LINE = "#090a0d", "#101114", "#2b2c30"
WHITE, MUTED, RED = "#fff9ef", "#bcbcc6", "#ff6152"
RAMP = ("#28292e", "#863542", "#c03b45", "#ff584b", "#ff9665", "#ffdb91")
SERIF = "".join(
    f'@font-face{{font-family:Instrument;src:url(data:font/woff2;base64,{b64encode((ASSETS / file).read_bytes()).decode()}) format("woff2");font-style:{style}}}'
    for file, style in (("serif.woff2", "normal"), ("serif-italic.woff2", "italic"))
)

CSS = """
text{font-family:Space,Arial,sans-serif;font-variant-numeric:tabular-nums}
.display{font-family:Instrument,Georgia,serif}
@media (prefers-reduced-motion:no-preference) {
 .enter{animation:land .83s cubic-bezier(.18,.82,.21,1) backwards}
 @keyframes land{from{opacity:0;transform:translateY(19px)}}
 .wave{animation:wave .53s cubic-bezier(.21,.69,.23,1) backwards;transform-box:fill-box;transform-origin:center}
 .grow{animation:grow .7s cubic-bezier(.2,.85,.3,1) backwards;transform-box:fill-box;transform-origin:bottom}
 @keyframes wave{0%{opacity:0;transform:translateY(9px) scale(.72)}75%{opacity:1;transform:translateY(-1px) scale(1.02)}100%{opacity:1;transform:none}}
 @keyframes grow{from{transform:scaleY(.05)}to{transform:scaleY(1)}}
}
"""


def svg(w, h, title, body, css="", serif=False):
    return f"""<svg id="still" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
    viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<title>{escape(title)}</title>
<style>
@font-face{{font-family:Space;src:url(data:font/woff2;base64,{FONT}) format("woff2");font-weight:400 700}}
{SERIF if serif else ""}{CSS}{css}
#still:target *{{animation:none!important}}
#still:target .pass,#still:target .light{{display:none}}
#still:target .glint{{opacity:.48}}
</style>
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

def enter(markup, delay):
    """Stage content with CSS only. Static renderers see the complete card."""
    return f'<g class="enter" style="animation-delay:{delay}ms">{markup}</g>'
