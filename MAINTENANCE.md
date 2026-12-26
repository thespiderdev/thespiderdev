# Maintaining the profile

The GitHub profile uses the root [README](README.md) and the pre-rendered SVGs in
[cards](cards). The README contains links and small-screen image choices.
Keep the two links in each project row adjacent so they fit on one line.
The README selects the same SVG with a `#still` fragment for reduced-motion visitors.
The image opens in its final state even if the browser does not pass that preference into the SVG.

## Preview and update

Run the following from this folder with Python 3.13. No packages or personal access tokens are needed.

- Run `python3 scripts/render.py` to render from the saved snapshot and create a local `preview.html`.
- Open `preview.html` in a browser to check the artwork and the links.
- Run `python3 scripts/render.py --refresh` to fetch new public data before rendering.
- Run `python3 -m unittest discover -s scripts` to check the data parser and generated files.

The [workflow](.github/workflows/refresh.yml) runs daily at 02:23 UTC, on manual dispatch,
and when assets, scripts or the workflow change on main. It uses the built-in GitHub
token to fetch public repository metadata and commit changes to the snapshot and artwork. The branch needs to allow
those writes. GitHub may disable scheduled workflows after an extended period
of repository inactivity.

## What the numbers mean

[activity.json](activity.json) contains dates, public contribution totals, star counts
and fork counts for the two featured projects. The calendar comes from [GitHub’s public contribution page](https://github.com/users/thespiderdev/contributions).
The two charts cover the same dates, so the first and last months can be partial.
The colour steps begin at 0, 1, 3, 7, 15 and 30 contributions in a day.
The longest streak counts consecutive active days within the displayed period.
The best day shows the largest daily contribution count.

If the calendar markup changes, check [activity.py](scripts/activity.py).
Missing days, incomplete tooltips and inconsistent totals stop the workflow before it commits.

## Editing the artwork

- [hero.py](scripts/hero.py) draws the animated web and reveals the header text. [art.py](scripts/art.py) defines shared colours, fonts and SVG helpers.
- [charts.py](scripts/charts.py) draws the calendar and the expandable monthly chart.
- [tiles.py](scripts/tiles.py) draws the product artwork and GitHub links. Keep the two repository names in [activity.py](scripts/activity.py) in the same order as the product cards.
- Update the README links and alternative text when changing the projects or bio.

The project marks come from [Lightswind UI](https://lightswind.com/brand/lightswind-mark-glass.svg) and [Animating Buttons](https://getbuttons.tech/brand/logo.svg?v=4).
The embedded fonts are distributed under the SIL Open Font License.
See the licenses for [Space Grotesk](assets/OFL.txt) and [Instrument Serif](assets/Instrument-Serif-OFL.txt).
