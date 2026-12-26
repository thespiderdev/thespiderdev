"""Plot the complete calendar, including partial months at each edge."""

from bisect import bisect_right
from calendar import month_abbr
from datetime import date, timedelta

from activity import summarize
from art import WHITE, MUTED, RAMP, RED, LINE, enter, panel, svg, text


def stamp(day):
    return f"{day.day} {month_abbr[day.month]} {day.year}"


def heatmap(days, small):
    start, end = date.fromisoformat(min(days)), date.fromisoformat(max(days))
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    weeks = (end - sunday).days // 7 + 1
    w, h, pad = (560, 268, 25) if small else (900, 263, 37)
    step = (w - 2*pad) / weeks
    side = step - (1.6 if small else 2.7)
    total = f"{sum(days.values()):,} contributions"
    dates = f"{stamp(start)} – {stamp(end)}"
    body = ""
    body += (f'<text class="display" font-size="{45 if small else 46}" x="{pad}" y="60" '
             f'letter-spacing="-.5" fill="{WHITE}">{sum(days.values()):,}<tspan dx="9" font-style="italic">contributions</tspan></text>')
    if small:
        body += text(pad, 88, dates, 19, 500, MUTED, -.3)
    else:
        body += text(w-pad, 52, dates, 17, 500, MUTED, -.2, "end")

    # Fixed thresholds make the colours comparable over time, even after a very busy day.
    y = 142 if small else 105
    columns = [[] for _ in range(weeks)]
    last_label = -10
    for stamp_iso, n in sorted(days.items()):
        day = date.fromisoformat(stamp_iso)
        col, row = divmod((day - sunday).days, 7)
        x = pad + col * step
        if day.day == 1 and col - last_label >= (7 if small else 3) and col < weeks - 2:
            body += text(x, y-13, month_abbr[day.month], 18 if small else 15, color=MUTED)
            last_label = col
        color = RAMP[bisect_right([1, 3, 7, 15, 30], n)]
        columns[col].append(f'<rect x="{x:.2f}" y="{y+row*step:.2f}" width="{side:.2f}" '
                            f'height="{side:.2f}" fill="{color}" rx="{1.8 if small else 3}"/>')
    body = panel(w, h) + enter(body, 960)
    for i, cells in enumerate(columns):
        body += f'<g class="wave" style="animation-delay:{1170+i*17}ms">{"".join(cells)}</g>\n'
    # Give the legend its own space so it never collides with a month label.
    legend = ""
    if small:
        legend += text(pad, 244, "Daily contributions", 19, color=MUTED)
        x, baseline, unit, size = 368, 243, 16, 18
    else:
        x, baseline, unit, size = 730, 241, 15, 15
    legend += text(x-10, baseline, "Less", size, color=MUTED, anchor="end")
    for i, color in enumerate(RAMP):
        legend += f'<rect x="{x+i*unit}" y="{baseline-unit+3}" width="{unit-3}" height="{unit-3}" rx="2" fill="{color}"/>'
    legend += text(x+len(RAMP)*unit+6, baseline, "More", size, color=MUTED)
    body += enter(legend, 1420)
    return svg(w, h+12, f"{total} from {stamp(start)} to {stamp(end)}", body, serif=True)


def monthly(days, small):
    months, active, streak = summarize(days)
    peak = max(days.values())
    w, h, pad = (560, 344, 25) if small else (900, 255, 37)
    body = panel(w, h) + text(pad-1, 53, "Monthly activity", 31, 700, WHITE, -1.3)
    width, baseline, height = (510, 190, 97) if small else (561, 192, 106)
    step = width / len(months)
    top = max(months.values()) or 1
    for i, (key, count) in enumerate(months.items()):
        x = pad + (i+.5)*step
        bar = count / top * height
        month = month_abbr[int(key[-2:])]
        color = RED if count == top else WHITE
        if count:
            body += (f'<rect class="grow" style="animation-delay:{i*38}ms" fill="{color}" '
                     f'x="{x-step*.37:.2f}" y="{baseline-bar:.2f}" width="{step*.74:.2f}" '
                     f'height="{bar:.2f}" rx="{min(4,bar*.3):.2f}"/>')
        body += enter(text(x, baseline-bar-9, count, 16 if small else 14, 600,
                     RED if count == top else MUTED, -.5, "middle"), 245+i*38)
        body += text(x, baseline+25, month, 16 if small else 14, 500, MUTED, -.5, "middle")
    if small:
        body += f'<path d="M25 238H535" stroke="{LINE}"/>'
        for i, (num, label) in enumerate(((active, "Active days"), (f"{streak}d", "Longest streak"), (peak, "Best day"))):
            x = 109 + 171*i
            body += text(x, 286, num, 37, 700, WHITE, -1.5, "middle")
            body += text(x, 317, label, 19, 500, MUTED, -.5, "middle")
    else:
        body += f'<path d="M628 32V223" stroke="{LINE}"/>'
        for i, (num, label) in enumerate(((active, "Active days"), (f"{streak}d", "Longest streak"), (peak, "Best day"))):
            y = 68 + i*68
            body += text(862, y, num, 32, 700, WHITE, -1.4, "end")
            body += text(658, y-3, label, 17, 500, MUTED, -.45)
    return svg(w, h+12, f"Monthly activity. {active} active days, longest streak {streak} days, peak {peak} contributions.", body)
