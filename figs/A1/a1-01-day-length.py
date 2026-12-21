"""A1, Chapter 1, fig:sky-day-length. The length of the day, sunrise to sunset with the centre of the Sun at -0.833
degrees (refraction and the radius of the Sun), over 2027 at the equator, in Hanoi, in Sydney and at 60 N: the columns
day_eq_h, day_hanoi_h, day_sydney_h and day_60n_h of sims/A1/skychart/out/year.csv.

The program checks the extremes of the caption: Hanoi 10.9 h and 13.4 h, Sydney 9.9 h and 14.4 h, 60 N 5.9 h and
18.9 h, and that the days at the equinoxes are a little over 12 h everywhere.
"""

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

YEAR = k.year()
DAY = np.array([r["day"] - 1 for r in YEAR])
# (column, label, series colour, dash)
SERIES = [
    ("day_eq_h", "equator", "series1", "solid"),
    ("day_hanoi_h", "Hanoi", "series2", "dashed"),
    ("day_sydney_h", "Sydney", "series3", "dotted"),
    ("day_60n_h", r"$60^\circ$ N", "series4", "dash dot"),
]
H = {col: np.array([r[col] for r in YEAR]) for col, *_ in SERIES}
EXTREMES = {"day_hanoi_h": (10.9, 13.4), "day_sydney_h": (9.9, 14.4), "day_60n_h": (5.9, 18.9)}
for col, (lo, hi) in EXTREMES.items():
    assert round(H[col].min(), 1) == lo and round(H[col].max(), 1) == hi, col
for i in (78, 265):                                  # 20 March and 23 September
    assert all(12.0 < H[col][i] < 12.25 for col in H)

X0, X1, Y0, Y1 = 0, 365, 4, 21

ALT = ("A graph of the length of the day in hours over the twelve months of 2027, for four latitudes. At the "
       "equator it stays near 12.1 hours all year. In Hanoi it swings between 10.9 hours in December and 13.4 hours "
       "in June. At 60 degrees north it swings between 5.9 hours in December and 18.9 hours in June. Sydney swings "
       "the other way, between 9.9 hours in June and 14.4 hours in December. All four curves cross near 12 hours at "
       "the equinoxes, in March and September.")


@figure("a1-01-day-length", size=(FULL, 2.7), aspect="auto", alt=ALT)
def day_length(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    f.axes("", "T_\\mathrm{day}", "", "h", xticks=MONTH_DAY, xticklabels=[""] * 13, yticks=range(4, 21, 2),
           over=(0.04 * (X1 - X0), 0.05 * (Y1 - Y0)))
    for m, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[m] + MONTH_DAY[m + 1]) / 2, Y0), name, pos="below", gap=3, color="mutedtext")
    for col, label, colour, dash in SERIES:
        c.path(f.pts(DAY, H[col]), color=colour, width=1.2, dash=dash)
        c.text(f(DAY[-1], H[col][-1]), label, pos="right", gap=4, color=colour)
    # the extremes of the caption, at the day of each, above a maximum and below a minimum
    for col, label, colour, dash in SERIES[1:]:
        for i, pos in ((int(np.argmax(H[col])), "above"), (int(np.argmin(H[col])), "below")):
            c.point(f(DAY[i], H[col][i]), r=1.8, color=colour)
            c.text(f(DAY[i], H[col][i]), f"{H[col][i]:.1f} h", pos=pos, gap=3, color=colour)
