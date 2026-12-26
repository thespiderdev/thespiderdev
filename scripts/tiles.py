"""Portfolio links and selected public repositories."""

from art import INK, WHITE, MUTED, RED, BLUE, GOLD, arrow, panel, pixel, svg, text

LINKS = [
    ("Work", RED, [
        ".....######.....",
        "....##....##....",
        "....##....##....",
        ".##############.",
        "################",
        "################",
        "################",
        ".######..######.",
        ".......##.......",
        "#######..#######",
        "################",
        "################",
        "################",
        ".##############.",
    ]),
    ("Projects", BLUE, [
        ".######.........",
        "########........",
        "################",
        "################",
        "#..............#",
        "....###########.",
        "...#############",
        "...#############",
        "..#############.",
        "..#############.",
        ".#############..",
        ".#############..",
        "#############...",
        "#############...",
    ]),
    ("Playground", GOLD, [
        "...####....####...",
        "..##############..",
        ".################.",
        ".###.############.",
        "####.#########.###",
        "##.....###########",
        "####.#######.#####",
        "####.#############",
        "##################",
        "######......######",
        "#####........#####",
        ".###..........###.",
    ]),
]

PROJECTS = [
    ("Animating Buttons", ("A community collection", "of animated buttons."), RED),
    ("FlipVerse", ("Digital warranties for", "online purchases."), BLUE),
    ("V-Do", ("A to-do list that lives", "in your Chrome toolbar."), GOLD),
]


def portfolio(i):
    label, color, sprite = LINKS[i]
    offset = i*4
    body = panel(292, 156, color, offset)
    body += pixel(offset+24, 31 if i == 2 else 23, 4, sprite, {"#": INK})
    body += arrow(offset+248, 25, 19)
    body += text(offset+22, 131, label, 36, 700, INK, -1.9)
    return svg(300, 156, f"{label} on thespider.dev", body)


def repository(i, info, small):
    label, desc, color = PROJECTS[i]
    offset, x = i*4, i*4+22
    height = 222 if small else 202
    body = panel(292, height, x=offset)
    stars, lang = info["stars"], info["language"]
    if small:
        lines = label.split()
        for j, line in enumerate(lines):
            body += text(x, 58+j*45, line, 41, 700, WHITE, -1.9)
        body += arrow(offset+243, 29, 21, color)
        star_y, unit, size = 149, 3, 33
    else:
        body += text(x, 47, label, 24, 700, WHITE, -1.05)
        body += arrow(offset+253, 28, 14, color)
        for j, line in enumerate(desc):
            body += text(x, 86+j*24, line, 18, 500, MUTED, -.4)
        body += f'<circle cx="{x+6}" cy="166" r="6" fill="{color}"/>'
        body += text(x+19, 172, lang, 16, 600, WHITE, -.35)
        x += 183
        star_y, unit, size = 156, 1.7, 17
    star = [
        ".....#.....", "....###....", "....###....", "###########",
        ".#########.", "..#######..", "...#####...", "..#######..",
        "..###.###..", "..#.....#..",
    ]
    body += pixel(x, star_y, unit, star, {"#": GOLD})
    body += text(x+unit*15, star_y+unit*9.5, f"{stars:,}", size, 600, WHITE, -.5)
    return svg(300, height, f"{label}. {' '.join(desc)} {lang}. {stars} stars.", body)
