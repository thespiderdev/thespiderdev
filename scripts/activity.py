"""Fetch only what a signed-out visitor can see on GitHub."""

from datetime import date
from html.parser import HTMLParser
import json
import os
import re
from urllib.request import Request, urlopen

USER = "thespiderdev"
REPOS = ("Animating-Buttons", "FlipVerse", "V-Do-Chrome-Extension")


class Calendar(HTMLParser):
    """The calendar's date cells and their tooltips are separate HTML elements."""

    def __init__(self):
        super().__init__()
        self.cells, self.counts = {}, {}
        self.target = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and a.get("data-date"):
            self.cells[a["id"]] = a["data-date"]
        if tag == "tool-tip" and a.get("for"):
            self.target = a["for"]
            self.parts = []

    def handle_data(self, data):
        if self.target:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self.target:
            match = re.match(r"\s*(No|[\d,]+)\s+contributions?\b", "".join(self.parts))
            if match:
                value = match[1].replace(",", "")
                self.counts[self.target] = 0 if value == "No" else int(value)
            self.target = None


def validate(days):
    dates = sorted(map(date.fromisoformat, days))
    if not 365 <= len(dates) <= 378 or (dates[-1] - dates[0]).days != len(dates) - 1:
        raise ValueError("Incomplete GitHub calendar. Keeping the last good cards.")
    if any(type(n) is not int or n < 0 for n in days.values()):
        raise ValueError("Invalid contribution count")


def parse_calendar(html):
    grid = Calendar()
    grid.feed(html)
    grid.close()
    days = {day: grid.counts[key] for key, day in grid.cells.items() if key in grid.counts}
    if len(days) != len(grid.cells):
        raise ValueError("Some dates have no contribution count")
    validate(days)
    heading = re.search(r'([\d,]+)\s+contributions?\s+in the last year', html)
    if heading and int(heading[1].replace(",", "")) != sum(days.values()):
        raise ValueError("Totals disagree with GitHub")
    return dict(sorted(days.items()))


def get(url):
    request = Request(url, headers={"User-Agent": f"{USER}-profile", "Accept-Language": "en"})
    # Hosted runners share an anonymous API quota. Keep the calendar signed out.
    token = os.getenv("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/repos/"):
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=25) as response:
        return response.read().decode("utf-8")


def refresh():
    days = parse_calendar(get(f"https://github.com/users/{USER}/contributions"))
    repos = {}
    for name in REPOS:
        metadata = json.loads(get(f"https://api.github.com/repos/{USER}/{name}"))
        if metadata["private"] or metadata["full_name"].lower() != f"{USER}/{name}".lower():
            raise ValueError(f"Unexpected repository for {name}")
        repos[name] = {"stars": int(metadata["stargazers_count"]), "language": metadata["language"]}
    return {"days": days, "repos": repos}


def summarize(days):
    validate(days)
    months = {}
    run = longest = 0
    for day, n in sorted(days.items()):
        months[day[:7]] = months.get(day[:7], 0) + n
        run = run + 1 if n else 0
        longest = max(run, longest)
    return months, sum(n > 0 for n in days.values()), longest
