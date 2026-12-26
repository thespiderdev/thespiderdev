"""Two linked product previews, each with its own GitHub statistics link."""

from base64 import b64encode
from math import cos, sin, tau
from random import Random

from art import ASSETS, WHITE, MUTED, arrow, enter, panel, svg, text

PROJECTS = (
    ("lightswind", "Lightswind UI", "Animated React components and", "page layouts built with Tailwind CSS."),
    ("animating-buttons", "Animating Buttons", "Try button animations, remix them", "and copy the code into your project."),
)

MOTION = """
.pass{display:none}
@media (prefers-reduced-motion:no-preference) {
 .project{animation:project .95s cubic-bezier(.21,.76,.24,1) backwards;transform-origin:225px 130px}
 .pass{display:inline;animation:pass 1.35s cubic-bezier(.32,0,.26,1) both}
 .numbers{animation:numbers .84s cubic-bezier(.17,.62,.3,1) backwards}
 @keyframes project{
  0%{opacity:0;transform:translateY(46px) rotate(var(--tilt)) scale(.89)}
  67%{opacity:1;transform:translateY(-2.5px) scale(.995)}
  85%{transform:translateY(1px)}
  100%{transform:none}
 }
 @keyframes pass{from{transform:translateX(-190px) skewX(-24deg)}to{transform:translateX(580px) skewX(-24deg)}}
 @keyframes numbers{from{transform:translateY(-360px)}to{transform:none}}
 .waveform{animation:breathe 9s ease-in-out infinite alternate;transform-origin:220px 97px}
 .logo{animation:float 6s ease-in-out infinite}
 .press{animation:press 4.8s ease-in-out infinite}
 .pointer{animation:pointer 4.8s cubic-bezier(.5,0,.25,1) infinite}
 .confetti{animation:burst 4.8s cubic-bezier(.2,.7,.2,1) infinite}
 @keyframes breathe{from{transform:scale(1.08) rotate(-4deg)}to{transform:scale(1.22,1.06) rotate(7deg)}}
 @keyframes float{0%,100%{transform:translateY(-3px)}50%{transform:translateY(4px)}}
 @keyframes press{0%,30%,41%,100%{transform:translateY(0)}33%,38%{transform:translateY(7px)}}
 @keyframes pointer{0%,100%{transform:translate(45px,14px)}28%,43%{transform:translate(0,0)}34%,38%{transform:translate(0,6px)}65%{transform:translate(32px,20px)}}
 @keyframes burst{0%,36%,100%{opacity:0;transform:scale(.08)}37%{opacity:1;transform:scale(.12)}51%{opacity:1}69%,99%{transform:scale(1);opacity:0}}
}
"""


def mark(name, x, y, width):
    data = b64encode((ASSETS / name).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{width}" height="{width}" xlink:href="data:image/svg+xml;base64,{data}"/>'


def lightswind():
    # Interleaved ribbons nod to the library's shader and particle components.
    art = ["""
<defs>
 <linearGradient id="dusk" x1=".25" y1="0" x2=".55" y2="1">
  <stop stop-color="#050711"/><stop offset=".6" stop-color="#121531"/><stop offset="1" stop-color="#111e55"/>
 </linearGradient>
 <radialGradient id="bloom">
  <stop stop-color="#8378ff" stop-opacity=".79"/><stop offset=".55" stop-color="#554cff" stop-opacity=".42"/><stop offset="1" stop-color="#4744fd" stop-opacity="0"/>
 </radialGradient>
 <linearGradient id="blue"><stop stop-color="#80d6ff"/><stop offset=".32" stop-color="#8271fc"/>
 <stop offset=".64" stop-color="#d4cbff"/><stop offset="1" stop-color="#65bbff"/></linearGradient>
</defs>
<rect width="444" height="176" fill="url(#dusk)"/>
<ellipse cx="222" cy="118" rx="278" ry="155" fill="url(#bloom)"/>
"""]
    rng = Random(33)
    for _ in range(84):
        art.append(f'<circle cx="{rng.randrange(443)}" cy="{rng.randrange(176)}" r="{rng.choice([.4,.6,.8,1])}" fill="white" opacity="{rng.uniform(.2,.8):.2f}"/>')
    art.append('<g class="waveform" fill="none" stroke="url(#blue)" stroke-width=".85">')
    for i in range(60):
        level = 104 + i*1.35
        art.append(f'<path d="M-80 {level:.1f} C120 {10+i*3} 137 {290-i*1.1:.1f} 300 {113+i*.85:.1f} S478 {80+i*2} 530 156" opacity="{.08+.65*(i/60)**3:.2f}"/>')
    for i in range(28):
        art.append(f'<path d="M-50 {178+i} Q50 {105-i*2} 192 {154+i} T510 {97-i*2}" opacity="{.45-i*.013:.2f}"/>')
    art.append('</g><g class="logo">' + mark("lightswind.svg",161,21,122) + '</g>')
    return "".join(art)


def buttons():
    art = ["""
<defs>
 <linearGradient id="ice" x2="1" y2=".6"><stop stop-color="#bccfff"/><stop offset=".52" stop-color="#e9efff"/><stop offset="1" stop-color="#b6c3ff"/></linearGradient>
 <linearGradient id="blue" x1=".45" y1="0" x2=".53" y2="1"><stop stop-color="#638aff"/><stop offset=".38" stop-color="#4169ed"/><stop offset="1" stop-color="#2a49dd"/></linearGradient>
 <pattern id="print" width="14" height="14" patternUnits="userSpaceOnUse"><circle r="1.2" cx="7" cy="7" fill="#344782" opacity=".22"/></pattern>
 <filter id="blur" x="-50%" y="-100%" width="200%" height="350%"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<rect width="444" height="176" fill="url(#ice)"/><rect width="444" height="176" fill="url(#print)"/>
<ellipse cx="222" cy="117" rx="97" ry="17" fill="#2540be" opacity=".38" filter="url(#blur)"/>
<rect x="118" y="58" width="208" height="69" rx="34" fill="#192dab"/>
<g class="press">
 <rect x="118" y="49" width="208" height="69" rx="34" fill="url(#blue)" stroke="#253ed9" stroke-width="1.5"/>
 <path d="M123 79Q128 53 154 53H290Q315 53 321 79" stroke="#a9c5ff" stroke-width="1.7" fill="none"/>
 <path d="M151 84L157 84 162 72 167 94 172 84H179" fill="none" stroke="#fff" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>
""", text(192,92,"Press me",24,600,"#fff",-.7), "</g>"]
    art.append('<g transform="translate(222 86)"><g class="confetti" opacity="0">')
    for i in range(24):
        t = i*tau/24
        x,y = (132+23*(i%3))*cos(t), (65+12*(i%3))*sin(t)
        color = ("#2346e8", "#ff4163", "#7842d0", "#ff9327")[i%4]
        art.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="5" height="11" rx="2" transform="rotate({i*37} {x:.1f} {y:.1f})" fill="{color}"/>')
    art.append("""</g></g><g transform="translate(279 97)"><g class="pointer">
<path d="M0 0L9 38L17 27L26 42L34 37L24 23L37 21Z" fill="#0a132b" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>
</g></g>""")
    return "".join(art)


def rolled(value, x, y, small, delay, key):
    # A single translated strip per counter keeps the numerals aligned.
    def label(number, offset):
        return text(x, y + offset + (10 if small else 7), f"{number:,}", 30 if small else 20, 550, WHITE, -.4)
    parts = [f'<clipPath id="{key}"><rect x="{x-2}" y="{y-20}" width="110" height="40"/></clipPath>',
             f'<g clip-path="url(#{key})"><g class="numbers" style="animation-delay:{delay}ms">']
    for i in range(9):
        parts.append(label(round(value * i / 9), (9-i)*40))
    return "".join(parts) + label(value, 0) + "</g></g>"


def showcase(i, small):
    _, title, one, two = PROJECTS[i]
    height = 260 if small else 302
    body = f'<g transform="translate({i*6} 0)">' + panel(444,height)
    body += f'<clipPath id="cover"><path d="M0 176V19Q0 0 19 0H425Q444 0 444 19V176Z"/></clipPath>'
    delay = 435 + i*165
    body += '<g clip-path="url(#cover)">' + (buttons() if i else lightswind())
    body += (f'<linearGradient id="beam"><stop stop-color="white" stop-opacity="0"/>'
             '<stop offset=".51" stop-color="white" stop-opacity=".18"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>'
             f'<rect class="pass" style="animation-delay:{delay+490}ms" width="132" height="176" fill="url(#beam)"/></g>')
    title_row = text(24,232 if small else 224,title,40 if small else 31,650,WHITE,-1.5)
    title_row += arrow(392 if small else 401,205 if small else 204,25 if small else 18,WHITE)
    body += enter(title_row, delay+195)
    if not small:
        body += enter(text(25,256,one,18,450,MUTED,-.3) + text(25,279,two,18,450,MUTED,-.3), delay+270)
    tilt = 2.4 if i else -2.4
    card = f'<g class="project" style="--tilt:{tilt}deg;animation-delay:{delay}ms">{body}</g></g>'
    return svg(450,height+2,f"{title}. {one} {two}",card,MOTION)


def repository(i, info, small):
    title = PROJECTS[i][1]
    stars, forks = info['stars'],info['forks']
    height = 92 if small else 65
    y = height/2
    body = f'<g transform="translate({i*6} 0)">' + panel(444,height)
    if not i:
        body += mark("lightswind.svg",19,y-17,34)
    else:
        body += mark("getbuttons.svg",21,y-15,30)
    body += text(61,y+(10 if small else 7),"GitHub",31 if small else 20,600,WHITE,-.7)
    body += f'<path transform="translate({201 if small else 233} {y}) scale({1.28 if small else .92})" d="M0 -12L3.6 -4L12 -3L6 3L7.6 11L0 7L-7.6 11L-6 3L-12 -3L-3.6 -4Z" fill="#ffd17a"/>'
    delay = 805 + i*125
    body += rolled(stars, 224 if small else 252, y, small, delay+120, "stars")
    body += f'<g transform="translate({338 if small else 349} {y}) scale({1.18 if small else .92})" stroke="{MUTED}" stroke-width="2" fill="none">'
    body += '<circle cx="-7" cy="-8" r="3"/><circle cx="7" cy="-8" r="3"/><circle cy="9" r="3"/><path d="M-7 -5V-2Q-7 1 0 1T7 -2V-5M0 1V6"/></g>'
    body += rolled(forks, 359 if small else 367, y, small, delay+215, "forks")
    return svg(450,height+10,f"{title} on GitHub. {stars} stars, {forks} forks.", enter(body+"</g>", delay), MOTION)
