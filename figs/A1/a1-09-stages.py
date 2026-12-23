"""A1, Chapter 9, fig:die-stages. How long each burning stage lasts at the centre of stars of 15 and 25 solar masses,
from Table I of Woosley, Heger and Weaver 2002 (woosley2002, data/A1/burning-stages): bars on a log axis of time from
a quarter of a day to ten million years, one row per stage, the star of 15 solar masses above the one of 25 in each row.

The program checks the numbers of tbl:die-stages and of the text: hydrogen 11.1 million years, silicon 18.3 days for
15 solar masses, silicon less than a day for 25; each stage shorter than the one before, except oxygen after neon.
"""

import math

from phb.figlib import FULL, figure, style

from _a1_09 import stages

DAY = 1 / 365.25
S15, S25 = stages(15.0), stages(25.0)
assert [s["stage"] for s in S15] == ["H", "He", "C", "Ne", "O", "Si"]
assert S15[0]["duration_yr"] == 1.11e7 and round(S15[-1]["duration_yr"] / DAY, 1) == 18.3
assert S25[-1]["duration_yr"] < DAY
for s in (S15, S25):
    d = [r["duration_yr"] for r in s]
    assert d[0] > d[1] > d[2] > d[3] and d[2] > d[4] > d[5]
NAMES = {"H": "hydrogen", "He": "helium", "C": "carbon", "Ne": "neon", "O": "oxygen", "Si": "silicon"}
X0, X1 = math.log10(DAY / 4), 7.0       # log10 of the years at the ends of the axis
W = 6.4

ALT = ("Bars on a log axis of time from a quarter of a day to ten million years, two bars for each of six fuels, for "
       "stars of 15 and 25 solar masses. Hydrogen lasts about 11 and 7 million years, helium 2 and 0.8 million years, "
       "carbon 2000 and 500 years, neon about 0.7 and 0.9 years, oxygen 2.6 and 0.4 years, and silicon 18 days "
       "and less than one day.")


def x(t: float) -> float:
    return (math.log10(t) - X0) / (X1 - X0) * W


@figure("a1-09-stages", size=(FULL, 2.6), aspect="auto", alt=ALT)
def stages_fig(c):
    c.path([(0, 0), (W + 0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    marks = [(DAY, "1 day"), (1.0, "1 yr"), (1e3, "1000 yr"), (1e6, ""), (1e7, "10 Myr")]     # 1 Myr: a bare tick
    for t, lab in marks:
        c.tick((x(t), 0), (0, 1))
        if lab:
            c.label((x(t), 0), rf"\text{{{lab}}}", pos="below", gap=2.6, tick=True)
    for j, (a, b) in enumerate(zip(S15, S25)):
        y = 3.3 - 0.55 * j
        for r, dy, col, k in ((a, 0.11, "series1", 0.35), (b, -0.11, "series2", 0.35)):
            c.region([(0, y + dy - 0.09), (x(r["duration_yr"]), y + dy - 0.09), (x(r["duration_yr"]), y + dy + 0.09),
                      (0, y + dy + 0.09)], color=col, k=k, edge=col)
        c.text((-0.08, y), NAMES[a["stage"]], pos="left", gap=0)
    c.region([(4.6, 0.95), (4.85, 0.95), (4.85, 1.1), (4.6, 1.1)], color="series1", k=0.35, edge="series1")
    c.text((4.9, 1.025), r"15 solar masses", pos="right", gap=0)
    c.region([(4.6, 0.65), (4.85, 0.65), (4.85, 0.8), (4.6, 0.8)], color="series2", k=0.35, edge="series2")
    c.text((4.9, 0.725), r"25 solar masses", pos="right", gap=0)
