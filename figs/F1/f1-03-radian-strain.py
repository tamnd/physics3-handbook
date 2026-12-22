"""F1, Chapter 3, fig:dim-radian-strain. Two dimensionless quantities. (a) One radian: the arc s of the circle has the
length of the radius r, so the angle s/r is 1. (b) The strain of a rubber band pulled from 10.0 cm to 12.5 cm: the
stretch of 2.5 cm divided by the first length.
"""

import math

from phb.figlib import FULL, figure, style

R = 1.0
L0, L1 = 10.0, 12.5
assert abs((L1 - L0) / L0 - 0.25) < 1e-12

ALT = ("Two panels. Panel a: a circle with its centre and two radii, each marked r. The arc between their ends is in "
       "the accent and marked s equals r, and the angle at the centre is marked 1 rad. Panel b: a rubber band drawn "
       "twice, one above the other. The upper band is marked 10.0 cm long. The lower band is pulled to 12.5 cm, and "
       "the extra 2.5 cm at its right end is in the accent. Under it is written strain equals 2.5 over 10.0 equals "
       "0.25.")


@figure("f1-03-radian-strain", size=(FULL, 2.3), panels=2, ratios=(1, 1.45), share=True, alt=ALT)
def radian_strain(a, b):
    o = (0.0, 0.0)
    a.circle(o, R, color="muted", width=style.CONSTR)
    p0, p1 = (R, 0.0), (R * math.cos(1.0), R * math.sin(1.0))
    a.path([p1, o, p0], color="ink", width=0.8)
    a.arc(o, R, 0, math.degrees(1.0), color="accent", width=1.6)
    a.arc(o, 0.28, 0, math.degrees(1.0), color="ink", width=0.6)
    a.label((0.5 * R, 0), "r", pos="below", gap=2)
    a.label((0.5 * p1[0], 0.5 * p1[1]), "r", pos="above left", gap=2)
    mid = (R * math.cos(0.5), R * math.sin(0.5))
    a.label(mid, "s = r", pos="right", gap=3, color="accent")
    a.label((0.3 * math.cos(0.5), 0.3 * math.sin(0.5)), r"1\ \mathrm{rad}", pos="right", gap=4)
    a.point(o, r=1.6)
    a.text((-1.0, 1.05), "(a)", pos="right")

    k = 0.22                                     # inches per cm
    x0 = 0.0
    for y, L, top in ((0.75, L0, True), (0.0, L1, False)):
        b.rounded_rect(x0, y - 0.07, x0 + L0 * k, y + 0.07, 0.06, color="ink", width=0.7, fill="white")
        if not top:
            b.rounded_rect(x0 + L0 * k - 0.06, y - 0.07, x0 + L * k, y + 0.07, 0.06, color="accent", width=0.7,
                           fill="white")
        b.path([(x0, y - 0.15), (x0, y - 0.3)], color="muted", width=style.CONSTR)
        b.path([(x0 + L * k, y - 0.15), (x0 + L * k, y - 0.3)], color="muted", width=style.CONSTR)
        b.arrow((x0, y - 0.24), (x0 + L * k, y - 0.24), color="ink", width=0.5, both=True)
        b.label((x0 + L * k / 2, y - 0.24), rf"{L:.1f}\ \mathrm{{cm}}", pos="below", gap=2)
    b.label((x0 + (L0 + L1) / 2 * k, 0.07), r"2.5\ \mathrm{cm}", pos="above", gap=3, color="accent")
    b.label((x0 + L1 * k / 2, -0.62), r"\text{strain} = \frac{2.5}{10.0} = 0.25", pos="below", gap=2)
    b.text((x0, 1.05), "(b)", pos="right")
