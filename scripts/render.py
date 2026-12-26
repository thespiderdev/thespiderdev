"""Render from the saved snapshot or fetch a new public snapshot with --refresh."""

from argparse import ArgumentParser
import json
from xml.etree import ElementTree

from activity import REPOS, refresh, validate
from art import ROOT
from hero import hero
from charts import heatmap, monthly
from tiles import PROJECTS, repository, showcase


def render(data):
    days = data["days"]
    validate(days)
    cards = {}
    for small in (False, True):
        suffix = "-mobile" if small else ""
        cards["web" + suffix] = hero(small)
        cards["calendar" + suffix] = heatmap(days, small)
        cards["monthly" + suffix] = monthly(days, small)
        for i, repo in enumerate(REPOS):
            slug = PROJECTS[i][0]
            cards[slug + suffix] = showcase(i, small)
            cards[slug + "-github" + suffix] = repository(i, data["repos"][repo], small)
    for card in cards.values():
        ElementTree.fromstring(card)
    return cards


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Fetch current public GitHub stats")
    args = parser.parse_args()
    snapshot = ROOT / "activity.json"
    data = refresh() if args.refresh else json.loads(snapshot.read_text(encoding="utf-8"))
    cards = render(data)
    out = ROOT / "cards"
    out.mkdir(exist_ok=True)
    for name, card in cards.items():
        (out / f"{name}.svg").write_text(card, encoding="utf-8")
    if args.refresh:
        snapshot.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {len(cards)} cards with {sum(data['days'].values()):,} contributions through {max(data['days'])}.")
    # The README uses GitHub-compatible HTML, so it can also be previewed directly.
    markup = (ROOT / "README.md").read_text(encoding="utf-8")
    preview = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Om Gawande · GitHub profile preview</title>
<style>
:root{color-scheme:light dark;background:#fff;color:#1f2328;--line:#d1d9e0;--link:#0969da}
@media(prefers-color-scheme:dark){:root{background:#0d1117;color:#f0f6fc;--line:#3d444d;--link:#4493f8}}
body{max-width:900px;margin:24px auto;padding:0 18px;font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
div{line-height:0}
img{max-width:100%;vertical-align:middle}
a{color:var(--link);text-decoration:none}
a:hover{text-decoration:underline}
summary{cursor:pointer}
h2{font-size:1.5em;font-weight:600;border-bottom:1px solid var(--line);margin:24px 0 16px;padding-bottom:7px;line-height:1.25}
@media(max-width:500px){body{margin:12px auto;padding:0 12px;font-size:14px}h2{margin:18px 0 12px}}
</style>
<body>
"""
    (ROOT / "preview.html").write_text(preview + markup + "</body></html>\n", encoding="utf-8")
