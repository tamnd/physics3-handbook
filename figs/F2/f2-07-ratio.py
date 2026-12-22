"""F2, Chapter 7, fig:cov-ratio. The ratio of two masses on one kitchen scale (ex:cov-ratio, _f2_07).

(a) The masses M1 = 250.0 g and M2 = 100.0 g as bars, each with the band +-U_KS (0.58 percent, the calibration of the
scale) about its top, drawn BAND = 10 times wider so that it can be seen. (b) u_r(m_1/m_2) =
sqrt(u_r1^2 + u_r2^2 - 2 r u_r1 u_r2), in percent on a log scale, for r from 0 to R_M = 0.9986, the correlation of the
two masses on one scale, which is marked; at r = 0 it is UR_RATIO_IND = 0.817 percent and at R_M it is UR_RATIO =
0.031 percent. The asserts check the printed numbers and that the curve ends at the module value.
"""

import math

import numpy as np

from _f2_07 import M1, M2, R_M, U_KS, UR_M1, UR_M2, UR_RATIO, UR_RATIO_IND

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BAND = 10


def ur(r):
    return 100 * math.sqrt(UR_M1 ** 2 + UR_M2 ** 2 - 2 * r * UR_M1 * UR_M2)


LAB_K, LAB_0, LAB_1, LAB_R = f"{100 * U_KS:.2f}", f"{ur(0):.3f}", f"{ur(R_M):.3f}", f"{R_M:.4f}"
assert (f"{M1:.1f}", f"{M2:.1f}", LAB_K) == ("250.0", "100.0", "0.58")
assert (LAB_0, LAB_1, LAB_R) == ("0.817", "0.031", "0.9986")
assert abs(ur(0) - 100 * UR_RATIO_IND) < 1e-12 and abs(ur(R_M) - 100 * UR_RATIO) < 1e-12
RS = np.concatenate([np.linspace(0, 0.9, 91), 1 - np.geomspace(0.1, 1 - R_M, 120)[1:]])

ALT = ("Two panels. (a) Two upright bars, m 1 and m 2, on an axis of mass in grams from 0 to 300: 250.0 g and 100.0 g. A shaded "
       "band about the top of each bar shows plus or minus 0.58 percent of its height, drawn ten times wider. "
       "(b) The relative standard uncertainty of the ratio in percent, on a log scale from 0.01 to 2, against r from "
       "0 to 1. The curve starts at 0.817 at r = 0, stays near it until r is close to 1, and then drops steeply to a "
       "marked dot at r = 0.9986, labelled 0.031.")


@figure("f2-07-ratio", size=(FULL, 2.3), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def ratio(a, b):
    f = ph.Frame(a, (0, 3), (0, 300), box=(0, 0, 1.6, 1.8))
    f.axes("", "m", "", "g", xticks=[], yticks=(0, 100, 200, 300), grid=False, over=0.12)
    for x, m, name in ((1, M1, "m_1"), (2, M2, "m_2")):
        a.polygon([f(x - 0.35, 0), f(x + 0.35, 0), f(x + 0.35, m), f(x - 0.35, m)], color="ink", width=style.CTRL,
                  fill=tint("muted", 0.6))
        d = BAND * U_KS * m
        a.polygon([f(x - 0.45, m - d), f(x + 0.45, m - d), f(x + 0.45, m + d), f(x - 0.45, m + d)],
                  color="accent", width=style.CTRL, fill=tint("accent", 0.7))
        a.label(f(x, m + d), rf"{m:.1f}\ \mathrm{{g}}", pos="above", gap=3)
        a.label(f(x, 0), name, pos="below", gap=3)
    a.caption = "the two masses"

    lo, hi = -2.0, math.log10(2.0)
    g = ph.Frame(b, (0, 1), (lo, hi), box=(0, 0, 2.6, 1.8))
    g.axes("r", r"u_\mathrm{r}(m_1/m_2)", "", r"\%", xticks=(0, 0.5, 1), yticks=(-2, -1, 0),
           yticklabels=("0.01", "0.1", "1"), grid=True, over=0.12)
    g.curve((RS, [math.log10(ur(r)) for r in RS]), color="accent", width=style.CURVE)
    g.point(0, math.log10(ur(0)), color="accent", r=1.9)
    b.label(g(0, math.log10(ur(0))), LAB_0, pos="above right", gap=3)
    g.point(R_M, math.log10(ur(R_M)), color="ink", r=1.9)
    b.label(g(R_M, math.log10(ur(R_M))), rf"{LAB_1}\ \text{{at}}\ r = {LAB_R}", pos="left", gap=4)
    b.caption = "the ratio"
