"""Procedural orb web with curved silk between the spokes and a ruby spider."""

from math import cos, sin, tau, hypot
from random import Random

from art import INK, WHITE, MUTED, RED, arrow, panel, svg, text

MOTION = """
@media (prefers-reduced-motion:no-preference) {
 .glint{transform-box:fill-box;transform-origin:center;animation:glint 5s ease-in-out infinite}
 .drift{animation:sway 9s ease-in-out infinite}
 .shine{animation:sweep 9s linear infinite}
 @keyframes glint{0%,42%,64%,100%{opacity:.16;transform:scale(.35)}54%{opacity:1;transform:scale(1)}}
 @keyframes sway{0%,100%{transform:translate(0,-2px) rotate(-.5deg)}50%{transform:translate(1px,3px) rotate(.7deg)}}
 @keyframes sweep{0%{stroke-dashoffset:450}55%,100%{stroke-dashoffset:-400}}
}
"""

DEFS = """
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
<linearGradient id="shell" x1="0" y1="0" x2=".84" y2="1">
 <stop stop-color="#ffb793"/><stop offset=".14" stop-color="#ff5645"/><stop offset=".31" stop-color="#ff261c"/>
 <stop offset=".56" stop-color="#960211"/><stop offset=".74" stop-color="#3c010d"/><stop offset="1" stop-color="#ea1018"/>
</linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2=".44" y2=".94">
 <stop stop-color="#ff3121"/><stop offset=".21" stop-color="#ffe1bc"/><stop offset=".26" stop-color="#ff5241"/>
 <stop offset=".52" stop-color="#e50710"/><stop offset=".84" stop-color="#6d000c"/><stop offset="1" stop-color="#ff3720"/>
</linearGradient>
<radialGradient id="gloss" cx=".32" cy=".22" r=".85">
 <stop stop-color="#fff1d4"/><stop offset=".1" stop-color="#ff7660"/><stop offset=".34" stop-color="#fa151b"/>
 <stop offset=".66" stop-color="#65010e"/><stop offset=".86" stop-color="#16010b"/><stop offset="1" stop-color="#d6060d"/>
</radialGradient>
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
    for i in range(n):
        x,y = at(i, 446)
        parts.append(f'<path d="M0 0L{x:.1f} {y:.1f}" stroke="#e8ada3" opacity=".41" stroke-width=".85"/>')
        if i % 3 == 1:
            parts.append(f'<path class="shine" style="animation-delay:-{i*.38:.1f}s" d="M0 0L{x:.1f} {y:.1f}" '
                         'stroke="#ffa797" stroke-width="1.25" stroke-dasharray="10 890"/>')
    for j, r in enumerate([23,33,44,56,70,86,104,125,150,179,214,254,302,360]):
        points = [at(i, r+rng.uniform(-.017,.017)*r) for i in range(n)]
        path = "M%.1f %.1f" % points[0]
        for i,(x,y) in enumerate(points):
            u,v = points[(i+1)%n]
            sag = rng.uniform(.85,.94)
            path += f"Q{(x+u)*sag/2:.1f} {(y+v)*sag/2:.1f} {u:.1f} {v:.1f}"
            if 60 < r < 300 and rng.random() < .3:
                s = rng.choice([.8,1,1,1.4,1.8])
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" fill="#ffe0c8" opacity=".84"/>')
                if s > 1:
                    parts.append(f'<g transform="translate({x:.1f} {y:.1f})"><path class="glint" style="animation-delay:-{rng.uniform(0,5):.1f}s" '
                                 'd="M0 -9Q.6 -.7 7 0Q.6 .7 0 9Q-.6 .7 -7 0Q-.6 -.7 0 -9" fill="#fff1e2"/></g>')
        parts.append(f'<path d="{path}" stroke="url(#silk)" opacity="{.55-j*.019:.2f}" stroke-width=".88" fill="none"/>')
    return "\n".join(parts)


def segment(a, b, width, tip):
    x, y = a
    dx, dy = b[0]-x, b[1]-y
    k = hypot(dx, dy)
    nx, ny = -dy/k, dx/k
    def p(frac, radius):
        return f"{x+dx*frac+nx*radius:.1f} {y+dy*frac+ny*radius:.1f}"
    return (f'<path fill="url(#shell)" stroke="#29020a" stroke-width="1.4" d="M{p(0,-width)} L{p(.67,-width*.74)} '
            f'L{p(1,-tip)} L{p(1,tip)} L{p(.26,width)} L{p(0,width*.74)}Z"/>'
            f'<path d="M{p(.02,-width*.87)} L{p(.66,-width*.53)} L{p(.99,-tip)}" stroke="url(#edge)" stroke-width="1.35" fill="none"/>')


def spider():
    legs = [
        [(8,10),(31,-6),(50,-62),(26,-118)],
        [(11,16),(43,9),(78,-27),(91,-80)],
        [(10,22),(48,30),(83,17),(111,45)],
        [(8,27),(33,54),(61,68),(65,125)],
    ]
    body = []
    for sign in (1,-1):
        body.append(f'<g transform="scale({sign} 1)">')
        for pts in legs:
            for i, (a,b) in enumerate(zip(pts,pts[1:])):
                body.append(segment(a,b,(5.4,4.6,3)[i],(4,3,.12)[i]))
            for x,y in pts[1:3]:
                body.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="url(#gloss)"/>')
        body.append('<path d="M5 33L13 44L7 54L9 44L2 40" fill="url(#shell)" stroke="#f83632" stroke-width=".6"/></g>')
    body.append("""
<path d="M0 -61C-26 -61 -36 -37 -28 -14Q-22 4 0 11Q22 4 28 -14C36 -37 26 -61 0 -61Z" fill="url(#gloss)" stroke="url(#edge)" stroke-width="1.6"/>
<path d="M-24 -43Q-16 -62 4 -57Q-15 -53 -24 -33Z" fill="#ffe2cd" opacity=".84"/>
<path d="M-21 -35L-8 -24L0 -32L8 -24L21 -35L10 -13L0 -5L-10 -13Z" fill="#26000a" opacity=".8"/>
<path d="M0 -25L6 -17L0 -9L-6 -17Z" fill="#ff5940"/>
<path d="M0 0C-25 -2 -20 25 -12 35Q0 45 12 35C20 25 25 -2 0 0Z" fill="url(#gloss)" stroke="url(#edge)" stroke-width="1.5"/>
<path d="M-13 12Q-12 3 0 3M-11 31L-6 35M11 31L6 35" fill="none" stroke="#ffdfb6" stroke-width="2" stroke-linecap="round"/>
""")
    return "".join(body)


def hero(small):
    w,h,x,y,scale = (560,360,463,116,.64) if small else (900,361,706,165,1)
    pad = 25 if small else 43
    body = panel(w,h,INK) + f'<defs>{DEFS}<clipPath id="bounds"><rect width="{w}" height="{h}" rx="19"/></clipPath></defs>'
    body += f'<g clip-path="url(#bounds)"><g transform="translate({x} {y}) scale({scale})"><g class="drift">'
    body += web() + '<g transform="rotate(24) scale(.93)">'+spider()+'</g></g></g>'
    body += f'<rect x="0" width="{x-60*scale}" height="{h}" fill="url(#veil)"/>'
    if small:
        body += '<rect width="560" height="360" fill="url(#floor)"/>'
    body += '</g>'
    body += text(pad, 53 if not small else 43, "Full-stack engineer", 20 if small else 17, 500, MUTED, -.2)
    name_y = 166 if not small else 134
    body += (f'<text x="{pad-3}" y="{name_y}" class="display" font-size="{72 if small else 102}" '
             f'letter-spacing="-2" fill="{WHITE}">Om <tspan font-style="italic">Gawande</tspan></text>')
    lines = ("I build web and mobile apps, from the API", "to the way a button feels when you tap it.")
    for i,line in enumerate(lines):
        body += text(pad, (236 if small else 223)+i*(33 if small else 29), line, 24 if small else 21, 450, "#dad9dc", -.46)
    body += text(pad, 329 if small else 316, "thespider.dev", 23 if small else 19, 600, RED, -.3)
    body += arrow(pad+(157 if small else 134), 312 if small else 302, 16 if small else 14, RED)
    return svg(w, h+10, "Om Gawande · Full-stack engineer · thespider.dev", body, MOTION, serif=True)
