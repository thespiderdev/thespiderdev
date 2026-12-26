from datetime import date, timedelta
import json
import re
import unittest

from activity import parse_calendar, summarize
from art import ROOT
from render import render


class TestProfile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "activity.json").read_text(encoding="utf-8"))

    def test_calendar(self):
        # The GitHub table is in weekday order. Dates and counts must match by ID.
        values = [0, 1, 1001, 2] + [0] * 361
        days = [(date(2024, 2, 27) + timedelta(days=i)).isoformat() for i in range(len(values))]
        html = "1,004 contributions in the last year"
        for i, day in enumerate(days):
            html += f'<td data-date="{day}" id="c{i}"></td>'
        for i in reversed(range(len(days))):
            n = values[i]
            value = f"{n:,}" if n else "No"
            html += f'<tool-tip for="c{i}">{value} contribution{"s" if n != 1 else ""} on ...</tool-tip>'
        self.assertEqual(parse_calendar(html), dict(zip(days, values)))
        months, active, streak = summarize(parse_calendar(html))
        self.assertEqual((months["2024-02"], months["2024-03"], active, streak), (1002, 2, 3, 3))
        for broken in ("", html.replace("1,004", "1,005"), html.replace('for="c0"', 'for="bad"')):
            with self.assertRaises(ValueError):
                parse_calendar(broken)

    def test_cards(self):
        cards = render(self.data)
        markup = (ROOT / "README.md").read_text(encoding="utf-8")
        linked = re.findall(r'(?:src|srcset)="\./cards/(.+?)\.svg"', markup)
        self.assertCountEqual(cards.keys(), linked)
        for key, svg in cards.items():
            self.assertEqual((ROOT / "cards" / f"{key}.svg").read_text(encoding="utf-8"), svg)
            self.assertNotIn("<script", svg)
            self.assertNotIn("href=\"http", svg)

    def test_empty_year(self):
        empty = {**self.data, "days": dict.fromkeys(self.data["days"], 0)}
        cards = render(empty)
        self.assertIn("0 contributions", cards["calendar"])
        self.assertIn("0 active days", cards["monthly"])
