"""F2, Chapter 6, fig:prp-best-angle. The relative standard uncertainty of the height of a tree, H = d tan(theta),
against the angle of sight from 0 to 90 degrees, for u(theta) = 0.5 degree and u_r(d) = 0.1 percent (_f2_06,
ex:prp-tree). The contribution of the angle, 2 u(theta)/sin(2 theta), is a U with its minimum of 1.75 percent at
45 degrees, drawn where it is below 6 percent. The distance gives a level line at 0.1 percent. The combined value
sqrt(0.1^2 + (2 u/sin 2 theta)^2), drawn thick, lies just above the U. A dot marks the tree of ex:prp-tree at 40
degrees, 1.78 percent (combined), and the region from 30 to 60 degrees under 2.02 percent, where the angle contributes
at most 2.02 percent, is shaded. The asserts check the numbers of the caption.
"""

import math

from _f2_06 import D_TREE, DEG, TH_TREE, U_DTREE, U_TH, rel_theta

from phb.figlib import figure, style
from phb.figlib import physics as ph

YMAX = 6.0
REL_D = 100 * U_DTREE / D_TREE


def ang(t):
    return 100 * rel_theta(t * DEG)


def comb(t):
    return math.hypot(REL_D, ang(t))


T0 = math.degrees(math.asin(200 * U_TH / YMAX)) / 2      # where the angle part reaches YMAX
BAND = ang(30)
assert round(U_TH / DEG, 3) == 0.5 and round(REL_D, 3) == 0.1 and round(TH_TREE / DEG, 3) == 40
assert round(ang(45), 2) == 1.75 and min(ang(t / 10) for t in range(100, 800)) == ang(45)
assert round(comb(40), 2) == 1.78 and round(BAND, 2) == 2.02 and abs(ang(60) - BAND) < 1e-12
assert all(ang(t) <= BAND + 1e-12 for t in range(30, 61)) and comb(45) - ang(45) < 0.003
assert 8 < T0 < 9 and abs(ang(T0) - YMAX) < 1e-9

ALT = ("A graph of the relative uncertainty u_r in percent, from 0 to 6, against the angle theta from 0 to 90 "
       "degrees. A U-shaped curve labelled 2u(theta)/sin 2theta comes down from 6 near 8 degrees to its lowest point, "
       "1.75, at 45 degrees, and rises again to 6 near 82 degrees. A thick curve labelled u_r(H) lies on the U, just "
       "above it. A level line at 0.1 is labelled u_r(d). A shaded rectangle runs from 30 to 60 degrees up to 2.02, "
       "where its top corners touch the U. A dot on the curve at 40 degrees is labelled tree, 1.78 percent, with a "
       "dashed line down to the axis.")


@figure("f2-06-best-angle", size=(4.6, 2.5), alt=ALT)
def best_angle(c):
    f = ph.Frame(c, (0, 90), (0, YMAX), box=(0, 0, 3.3, 2.1))
    f.axes(r"\theta", r"u_\mathrm{r}", r"{}^\circ", r"\%", xticks=(0, 15, 30, 45, 60, 75, 90), yticks=(0, 2, 4, 6),
           grid=False, over=0.15)
    c.region([f(30, 0), f(60, 0), f(60, BAND), f(30, BAND)], color="accent")
    c.label(f(60, BAND), f"{BAND:.2f}\\,\\%", pos="below right", gap=3, size="footnotesize")
    f.curve(comb, T0, 90 - T0, color="ink", width=1.6 * style.CURVE)
    pts = f.curve(ang, T0, 90 - T0, color="accent", width=style.CTRL)
    c.label(pts[12], r"2u(\theta)/\sin 2\theta", pos="right", color="accent", gap=4)
    c.segment(f(0, REL_D), f(90, REL_D), color="muted", width=style.VECTOR)
    c.label(f(1, REL_D), r"u_\mathrm{r}(d)", pos="above right", color="muted", gap=3)
    c.label(f(78, comb(78)), r"u_\mathrm{r}(H)", pos="right", gap=4)
    c.label(f(45, ang(45)), f"{ang(45):.2f}", pos="below", gap=3, size="footnotesize")
    c.segment(f(40, 0), f(40, comb(40)), color="muted", width=style.CTRL, dash="dashed")
    c.point(f(40, comb(40)), color="ink", r=2.0)
    c.label(f(40, comb(40)), f"\\text{{tree}}, {comb(40):.2f}\\,\\%", pos="below left", gap=4)
