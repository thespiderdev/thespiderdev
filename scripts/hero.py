"""Procedural orb web with curved silk between the spokes."""

from math import cos, sin, tau
from random import Random

from art import INK, WHITE, MUTED, RED, arrow, enter, panel, svg, text

MOTION = """
.light{display:none}
@media (prefers-reduced-motion:no-preference) {
 .spokes{animation:extend 1.05s cubic-bezier(.22,.72,.24,1) .1s backwards;transform-origin:0 0}
 .thread{stroke-dasharray:1 1;animation:weave 1.04s cubic-bezier(.3,.7,.15,1) backwards}
 .beads{animation:appear .72s ease-out .77s backwards}
 .light{display:inline;animation:light 6.8s cubic-bezier(.37,0,.31,1) 1.45s infinite backwards}
 .arrow-tip{animation:point 3.6s ease-in-out 1.6s infinite}
 @keyframes extend{from{transform:scale(.04);opacity:0}}
 @keyframes weave{from{stroke-dashoffset:1;opacity:0}to{stroke-dashoffset:0}}
 @keyframes appear{from{opacity:0}}
 @keyframes light{0%{transform:translateX(-220px)}35%,100%{transform:translateX(610px)}}
 @keyframes point{0%,35%,100%{transform:none}18%{transform:translate(3px,-3px)}}
 .glint{transform-box:fill-box;transform-origin:center;animation:glint 5s ease-in-out infinite}
 .drift{animation:sway 9s ease-in-out infinite}
 .shine{animation:sweep 9s linear infinite}
 @keyframes glint{0%,42%,64%,100%{opacity:.16;transform:scale(.35)}54%{opacity:1;transform:scale(1)}}
 @keyframes sway{0%,100%{transform:translate(0,-2px) rotate(-.5deg)}50%{transform:translate(1px,3px) rotate(.7deg)}}
 @keyframes sweep{0%{stroke-dashoffset:450}55%,100%{stroke-dashoffset:-400}}
}
"""

DEFS = """
<linearGradient id="warmth">
 <stop stop-color="#ff5c4a" stop-opacity="0"/><stop offset=".5" stop-color="#ff5c4a"/>
 <stop offset="1" stop-color="#ff5c4a" stop-opacity="0"/>
</linearGradient>
<radialGradient id="red-halo">
 <stop stop-color="#ab101b" stop-opacity=".53"/><stop offset=".39" stop-color="#730916" stop-opacity=".32"/>
 <stop offset="1" stop-color="#600710" stop-opacity="0"/>
</radialGradient>
<radialGradient id="silk">
 <stop stop-color="#f79078"/><stop offset=".37" stop-color="#efb0a6"/>
 <stop offset=".73" stop-color="#bb948e"/><stop offset="1" stop-color="#937476"/>
</radialGradient>
<linearGradient id="veil"><stop offset=".36" stop-color="#090a0d"/><stop offset=".57" stop-color="#090a0d" stop-opacity=".72"/><stop offset=".97" stop-color="#090a0d" stop-opacity="0"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset=".47" stop-color="#090a0d" stop-opacity="0"/><stop offset=".7" stop-color="#090a0d"/></linearGradient>
"""


def web():
    rng = Random(231)
    n = 22
    angles = [(i+rng.uniform(-.19,.19))*tau/n for i in range(n)]
    lengths = [rng.uniform(.94,1.06) for i in range(n)]
    def at(i, r):
        a = angles[i % n]
        return r*cos(a)*lengths[i % n], r*sin(a)*lengths[i % n]
    parts = ['<circle r="297" fill="url(#red-halo)"/>']
    parts.append('<g class="spokes">')
    beads = []
    for i in range(n):
        x,y = at(i, 446)
        parts.append(f'<path d="M0 0L{x:.1f} {y:.1f}" stroke="#e8ada3" opacity=".41" stroke-width=".85"/>')
        if i % 3 == 1:
            parts.append(f'<path class="shine" style="animation-delay:-{i*.38:.1f}s" d="M0 0L{x:.1f} {y:.1f}" '
                         'stroke="#ffa797" stroke-width="1.25" stroke-dasharray="10 890"/>')
    parts.append('</g>')
    for j, r in enumerate([23,33,44,56,70,86,104,125,150,179,214,254,302,360]):
        points = [at(i, r+rng.uniform(-.017,.017)*r) for i in range(n)]
        path = "M%.1f %.1f" % points[0]
        for i,(x,y) in enumerate(points):
            u,v = points[(i+1)%n]
            sag = rng.uniform(.85,.94)
            path += f"Q{(x+u)*sag/2:.1f} {(y+v)*sag/2:.1f} {u:.1f} {v:.1f}"
            if 60 < r < 300 and rng.random() < .3:
                s = rng.choice([.8,1,1,1.4,1.8])
                beads.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" fill="#ffe0c8" opacity=".84"/>')
                if s > 1:
                    beads.append(f'<g transform="translate({x:.1f} {y:.1f})"><path class="glint" style="animation-delay:-{rng.uniform(0,5):.1f}s" '
                                 'd="M0 -9Q.6 -.7 7 0Q.6 .7 0 9Q-.6 .7 -7 0Q-.6 -.7 0 -9" fill="#fff1e2"/></g>')
        parts.append(f'<path class="thread" pathLength="1" style="animation-delay:{125+j*52}ms" d="{path}" stroke="url(#silk)" opacity="{.55-j*.019:.2f}" stroke-width=".88" fill="none"/>')
    parts.append('<g class="beads">' + "".join(beads) + '</g>')
    return "\n".join(parts)


def hero(small):
    w,h,x,y,scale = (560,360,463,116,.64) if small else (900,361,706,165,1)
    pad = 25 if small else 43
    body = panel(w,h,INK) + f'<defs>{DEFS}<clipPath id="bounds"><rect width="{w}" height="{h}" rx="19"/></clipPath></defs>'
    body += f'<g clip-path="url(#bounds)"><g transform="translate({x} {y}) scale({scale})"><g class="drift">'
    body += web() + "</g></g>"
    body += f'<rect x="0" width="{x-60*scale}" height="{h}" fill="url(#veil)"/>'
    if small:
        body += '<rect width="560" height="360" fill="url(#floor)"/>'
    body += '</g>'
    body += enter(text(pad, 53 if not small else 43, "Full-stack engineer", 20 if small else 17, 500, MUTED, -.2), 0)
    # Each word moves independently. The highlight is clipped to the same glyphs.
    for word, left, delay, style in (("Om", pad-3, 90, "normal"), ("Gawande", 118 if small else 178, 215, "italic")):
        name = (f'<text class="display" x="{left}" y="{134 if small else 166}" font-size="{72 if small else 102}" '
                f'letter-spacing="-2" font-style="{style}" fill="{WHITE}">{word}</text>')
        body += enter(name, delay)
        body += (f'<clipPath id="word-{word}">{name}</clipPath><g clip-path="url(#word-{word})">'
                 '<rect class="light" x="0" y="0" width="196" height="200" fill="url(#warmth)" style="opacity:.93"/></g>')
    lines = ("I build web and mobile apps, from the API", "to the way a button feels when you tap it.")
    for i, line in enumerate(lines):
        body += enter(text(pad, (236 if small else 223)+i*(33 if small else 29), line, 24 if small else 21,
                           450, "#dad9dc", -.46), 355 + i*85)
    link = text(pad, 329 if small else 316, "thespider.dev", 23 if small else 19, 600, RED, -.3)
    icon = arrow(pad+(157 if small else 134), 312 if small else 302, 16 if small else 14, RED)
    body += enter(link + f'<g class="arrow-tip">{icon}</g>', 545)
    return svg(w, h+10, "Om Gawande · Full-stack engineer · thespider.dev", body, MOTION, serif=True)
