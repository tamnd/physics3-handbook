"""A1, Chapter 4, fig:tel-lab-gan-map. The reports of Globe at Night 2025 under a clear sky: (a) a map of the world
(longitude and latitude drawn as a square grid) with a dot for each cell of 2 by 2 degrees that holds reports, in
three shades by the median chart of the cell (limiting magnitude 1 to 2, 3 to 4, 5 to 7); (b) the number of reports
of each chart, 1 to 7.

The reports are those of data/A1/globe-at-night/extract/gan2025.csv (CC BY 4.0) with a clear sky, a chart from 1 to
7 and a place between 60 S and 75 N (a few reports put the observer at a pole): 6301 reports from 70 countries, 572
of them south of the equator, in 441 cells. A median of two charts that falls on a half (2.5, 4.5) goes to the
brighter shade. The land is Natural Earth at 1:110m, as in a1-02-eclipse-paths. The program checks the numbers of
the text: the counts of the charts, the median 3 and the mean 3.4.
"""

import collections
import statistics

import _a1_04 as k
from phb.figlib import FILL, FULL, figure, style, tint
from phb.figlib import physics as ph

REP = k.gan_clear()
N = collections.Counter(r["lm"] for r in REP)
assert len(REP) == 6301 and [N[m] for m in range(1, 8)] == [805, 1240, 1426, 1065, 823, 823, 119]
assert statistics.median(r["lm"] for r in REP) == 3 and round(statistics.mean(r["lm"] for r in REP), 1) == 3.4
assert len({r["country"].split(" - ")[0] for r in REP}) == 70 and sum(r["lat"] < 0 for r in REP) == 572
CELLS = collections.defaultdict(list)
for r in REP:
    CELLS[(int((r["lat"] + 90) // 2), int((r["lon"] + 180) // 2))].append(r["lm"])
SHADES = ((1, 2, "series1", "1 to 2"), (3, 4, "series2", "3 to 4"), (5, 7, "series3", "5 to 7"))


def shade(m: float) -> int:
    """The shade of a cell of median chart m: 0 for 1 to 2, 1 for 3 to 4, 2 for 5 to 7 (a half goes brighter)."""
    return 0 if m <= 2.5 else (1 if m <= 4.5 else 2)


BY = [[(2 * i - 89, 2 * j - 179) for (i, j), v in CELLS.items() if shade(statistics.median(v)) == s] for s in range(3)]
assert [len(b) for b in BY] == [109, 182, 150]
LON0, LON1, LAT0, LAT1 = -180, 180, -60, 75

ALT = ("Two panels. (a) A map of the world from 60 degrees south to 75 degrees north, with the land in grey and a dot "
       "for each square of 2 by 2 degrees with reports of Globe at Night in 2025 under a clear sky, in three shades by"
       " the faintest stars seen there: magnitude 1 to 2, 3 to 4 and 5 to 7. The dots crowd the United States and "
       "Europe, where the three shades mix. The squares of Japan and South America lean to the bright-sky shade, those"
       " of Australia to the dark-sky shade. Africa and Asia have fewer dots, and Vietnam almost none. (b) A bar chart"
       " of the 6301 reports by the chart chosen, 1 to 7: 805, 1240, 1426, 1065, 823, 823 and 119; the median is 3.")


def lon_text(x: int) -> str:
    return "0°" if x == 0 else f"{abs(x)}° {'E' if x > 0 else 'W'}"


def lat_text(y: int) -> str:
    return "0°" if y == 0 else f"{abs(y)}° {'N' if y > 0 else 'S'}"


def world(c):
    c.view(LON0, LON1, LAT0, LAT1)
    for poly in k.land():
        c.path(poly, color="muted", width=0.3, closed=True, fill=tint("muted", 0.8), layer=FILL)
    for x in range(-120, 121, 60):
        c.path([(x, LAT0), (x, LAT1)], color="light", width=style.GRID)
        c.text((x, LAT0), lon_text(x), pos="below", gap=2.5, color="mutedtext", size="footnotesize")
    for y in (-30, 0, 30, 60):
        c.path([(LON0, y), (LON1, y)], color="light", width=style.GRID)
        c.text((LON0, y), lat_text(y), pos="left", gap=2.5, color="mutedtext", size="footnotesize")
    c.path([(LON0, LAT0), (LON1, LAT0), (LON1, LAT1), (LON0, LAT1)], color="ink", width=style.AXIS, closed=True)
    for pts, (_, _, col, _) in zip(BY, SHADES):
        for lat, lon in pts:
            c.point((lon, lat), color=col, r=1.1)
    for i, (_, _, col, name) in enumerate(SHADES):
        y = -18 - 12 * i
        c.point((-172, y), color=col, r=1.8)
        c.text((-172, y), name, pos="right", gap=4, halo=True)


def bars(c):
    f = ph.Frame(c, (0.3, 7.9), (0, 1600), box=(0, 0, 3.0, 2.4))
    f.axes("", "", xticks=[], yticks=[0, 500, 1000, 1500], grid=False)
    for m in range(1, 8):
        col = next(s[2] for s in SHADES if s[0] <= m <= s[1])
        c.path([f(m - 0.38, 0), f(m + 0.38, 0), f(m + 0.38, N[m]), f(m - 0.38, N[m])], color=col, width=0.4,
               closed=True, fill=tint(col, 0.35), layer=FILL)
        c.label(f(m, 0), str(m), pos="below", gap=2.5, size="footnotesize")
    c.text(f(4.1, 0), "chart (limiting magnitude)", pos="below", gap=13)
    c.text(f(0.3, 1600), "reports", pos="right", gap=6)


@figure("a1-04-lab-gan-map", size=(FULL, 2.2), panels=2, share=False, ratios=(2.3, 1.2), alt=ALT)
def lab_gan_map(a, b):
    world(a)
    bars(b)
