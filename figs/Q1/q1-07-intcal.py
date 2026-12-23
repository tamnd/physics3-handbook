"""Q1, Chapter 7, fig:dcy-intcal. The radiocarbon calibration curve IntCal20 (Reimer and others 2020, data/Q1/intcal20):
(a) the radiocarbon age against the calendar age, both in thousands of years before 1950, with the line of equal ages;
(b) a close view from 12 500 to 13 500 cal BP with the band of one standard deviation, and the bone of
ex:dcy-bone-calibrated: the conventional age 8033 ln 4 = 11 136 yr BP meets the curve once, at 13 091 cal BP."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import rows  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels. Panel (a): radiocarbon age in thousands of years, 0 to 50, on the vertical axis, against calendar "
       "age in thousands of years before 1950, 0 to 55, on the horizontal axis. A thin dashed line marks equal ages. "
       "The IntCal20 curve runs a little above the dashed line up to about 2.5 thousand years and below it beyond, by "
       "up to about 5.3 thousand years near 39 thousand. Panel (b): a close view from 12.5 to 13.5 thousand calendar years and 10.4 "
       "to 11.7 thousand radiocarbon years. The curve with its shaded band rises from left to right with wiggles. A "
       "horizontal line at 11 136 meets it once, at 13.09 thousand calendar years, and a vertical line drops from "
       "there to the axis.")

R = [(int(r["cal_bp"]), int(r["c14_age"]), int(r["c14_sigma"])) for r in rows("intcal20", "intcal20")]
AGE = 5568 / math.log(2) * math.log(4)                       # the conventional age of the bone, ex:dcy-bone-calibrated
NEAR = [r for r in R if 12500 <= r[0] <= 13500]
CROSS = [a1 + (AGE - b1) * (a2 - a1) / (b2 - b1) for (a1, b1, _), (a2, b2, _) in zip(NEAR, NEAR[1:])
         if (b1 - AGE) * (b2 - AGE) <= 0 and b1 != b2]
GAP = max(R, key=lambda r: r[0] - r[1])
assert f"{AGE:.0f}" == "11136" and len(CROSS) == 1 and f"{CROSS[0]:.0f}" == "13091"
assert GAP[0] == 39000 and GAP[0] - GAP[1] == 5332 and R[0][:2] == (0, 199) and len(R) == 741
assert min(b for _, b, _ in NEAR) > 10400 and max(b for _, b, _ in NEAR) < 11700
assert max(b for _, b, _ in R) < 52000 and all(a - b > 0 for a, b, _ in R if a >= 2500) and max(a for a, b, _ in R if a <= b) == 2400


@figure("q1-07-intcal", size=(FULL, 2.6), alt=ALT)
def intcal(c):
    g = ph.Frame(c, (0, 55), (0, 52), box=(0, 0, 3.2, 2.8))
    g.axes("", "", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 10, 20, 30, 40, 50])
    c.text(g(55, 0) + (0.3, -0.42), "calendar age (1000 yr)", pos="left")
    c.text(g(0, 52) + (0.12, 0.38), "radiocarbon age (1000 yr)", pos="right")
    c.segment(g(0, 0), g(50, 50), color="muted", width=style.CTRL, dash="dashed")
    g.curve(([a / 1000 for a, _, _ in R], [b / 1000 for _, b, _ in R]), color="series1")
    c.text(g(0, 52) + (0.15, -0.05), "(a)", pos="below right")
    h = ph.Frame(c, (12.5, 13.5), (10.4, 11.7), box=(4.7, 0, 7.9, 2.8))
    h.axes("", "", xticks=[12.5, 12.75, 13, 13.25, 13.5], yticks=[10.4, 10.6, 10.8, 11, 11.2, 11.4, 11.6],
           xticklabels=["12.5", "", "13", "", "13.5"])
    c.text(h(13.5, 10.4) + (0.3, -0.42), "calendar age (1000 yr)", pos="left")
    c.text(h(12.5, 11.7) + (0.12, 0.38), "radiocarbon age (1000 yr)", pos="right")
    band = [h(a / 1000, (b + s) / 1000) for a, b, s in NEAR] + [h(a / 1000, (b - s) / 1000) for a, b, s in NEAR[::-1]]
    c.region(band, color="series1", k=0.75)
    h.curve(([a / 1000 for a, _, _ in NEAR], [b / 1000 for _, b, _ in NEAR]), color="series1", width=style.VECTOR)
    x = CROSS[0] / 1000
    c.segment(h(12.5, AGE / 1000), h(x, AGE / 1000), color="series2", width=style.VECTOR)
    c.segment(h(x, AGE / 1000), h(x, 10.4), color="series2", width=style.VECTOR, dash="dashed")
    c.text(h(12.55, AGE / 1000) + (0, 0.12), "11 136", pos="right", color="series2")
    c.text(h(x, 10.4) + (0.08, 0.2), f"{CROSS[0]:,.0f}".replace(",", " "), pos="right", color="series2")
    c.text(h(12.5, 11.7) + (0.15, -0.05), "(b)", pos="below right")
