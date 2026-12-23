"""A1, Chapter 7, fig:str-exr-cycle (exr:str-cycle-read). The 13-month smoothed sunspot number from 1950 to 2026,
with a grid of 2 years and 25 units for reading the maxima. Data: WDC-SILSO, Royal Observatory of Belgium, Brussels
(data/A1/silso-sunspots, sn-smoothed.csv and sn-cycles.csv).

The program checks the numbers of the solution: seven maxima in the range, of the cycles 19 to 25, from March 1958 at
285.0 to October 2024 at 160.9, 66.6 years apart, so 11.1 years on average.
"""

import os

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib.physics import Frame

from _a1_07 import SILSO, rows

SMO = [r for r in rows(os.path.join(SILSO, "sn-smoothed.csv")) if 1950 <= r["decimal_year"] <= 2026.5]
CYC = [r for r in rows(os.path.join(SILSO, "sn-cycles.csv")) if r["cycle"] >= 19]
MAXY = [r["max_year"] + (r["max_month"] - 0.5) / 12 for r in CYC]
assert [int(r["cycle"]) for r in CYC] == list(range(19, 26))
assert CYC[0]["max_sn_smoothed"] == 285.0 and CYC[-1]["max_sn_smoothed"] == 160.9
assert abs((MAXY[-1] - MAXY[0]) - 66.6) < 0.05 and abs((MAXY[-1] - MAXY[0]) / 6 - 11.1) < 0.01
# the curve reaches each maximum of the table within the range of the figure
for r, x in zip(CYC, MAXY):
    near = [s["sn_smoothed"] for s in SMO if abs(s["decimal_year"] - x) < 0.05 and s["sn_smoothed"] != ""]
    assert near and abs(max(near) - r["max_sn_smoothed"]) < 0.5, (r, near)

ALT = ("A graph of the smoothed sunspot number from 1950 to 2026 on a fine grid. The curve has seven smooth humps "
       "about eleven years apart. The first, near 1958, is the highest, near 285; the one near 2014 is the lowest, "
       "near 116; the last, near the end of 2024, reaches about 160.")


@figure("a1-07-exr-cycle", size=(WIDE, 2.2), alt=ALT, aspect="auto")
def cycle(c):
    f = Frame(c, (1950, 2026), (0, 300), box=(0, 0, 5.0, 2.6))
    f.axes("", "", xticks=range(1950, 2030, 10), yticks=range(0, 301, 50), grid=False, over=(0.06, 0.06))
    for x in range(1952, 2026, 2):
        f.curve(([x, x], [0, 300]), color="muted", width=style.CONSTR)
    for y in range(25, 301, 25):
        f.curve(([1950, 2026], [y, y]), color="muted", width=style.CONSTR)
    c.text(f(1950, 300) + (0.06, 0.08), "sunspot number", pos="right", gap=4)
    xs = np.array([s["decimal_year"] for s in SMO if s["sn_smoothed"] != ""])
    ys = np.array([s["sn_smoothed"] for s in SMO if s["sn_smoothed"] != ""])
    f.curve((xs, ys), color="accent", width=style.CURVE)
