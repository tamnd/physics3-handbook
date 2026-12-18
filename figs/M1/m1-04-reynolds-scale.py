"""M1, Chapter 4, fig:reynolds-scale. Moving bodies on a logarithmic scale of the Reynolds number Re = rho v d/eta.

The values are orders of magnitude, from typical sizes and speeds: a bacterium of 1 um at 30 um/s in water (3e-5); a fog
drop of 20 um at its Stokes speed of 1.2 cm/s in air (0.016); raindrops of 0.1 mm at 0.27 m/s and of 2 mm at 6.5 m/s
(1.8 and 860, the speeds of Gunn and Kinzer); a tennis ball of 6.7 cm at 30 m/s (1.3e5); a cyclist of about 0.5 m at
9 m/s (3e5); a large plane with a wing chord of about 4 m at 250 m/s (7e7). Linear drag holds for Re much less than 1;
quadratic drag with a steady C_D holds from about 1e3, and the drag stays quadratic to the right.
"""

import math

from _m1_04 import DRAG, ETA_AIR, RHO_AIR

from phb.figlib import FULL, figure, style, tint


def re_air(v, d):
    return RHO_AIR * v * d / ETA_AIR


assert abs(re_air(0.27, 1e-4) - 1.8) < 0.05 and abs(re_air(6.5, 2e-3) / 860 - 1) < 0.01
assert abs(re_air(30, 0.067) / 1.33e5 - 1) < 0.01 and abs(re_air(9, 0.5) / 3e5 - 1) < 0.01
assert abs(re_air(250, 4.2) / 7e7 - 1) < 0.01

# (log10 Re, name, value label, height of the leader, side of the label)
BODIES = [(math.log10(3e-5), "bacterium", "3\\times10^{-5}", 0.45, ""),
          (math.log10(0.016), "fog drop", "0.016", 1.25, ""),
          (math.log10(1.8), "raindrop, 0.1 mm", "1.8", 0.45, ""),
          (math.log10(860), "raindrop, 2 mm", "860", 1.25, ""),
          (math.log10(1.3e5), "tennis ball", "1.3\\times10^{5}", 0.85, ""),
          (math.log10(3e5), "cyclist", "3\\times10^{5}", 0.3, "right"),
          (math.log10(7e7), "plane", "7\\times10^{7}", 1.25, "")]

X0, X1 = -6, 9
S = 0.36   # drawing units for each decade

ALT = ("A horizontal logarithmic scale of the Reynolds number from 10 to the minus 6 to 10 to the 9. A shaded band at the "
       "left, below 1, is marked linear drag; a shaded band from 1000 to the right end is marked quadratic drag. Marks on "
       "the scale, from left to right: a bacterium at 3 times 10 to the minus 5, a fog drop at 0.016, a raindrop of 0.1 "
       "millimetre at 1.8, a raindrop of 2 millimetres at 860, a tennis ball at 1.3 times 10 to the 5, a cyclist at 3 "
       "times 10 to the 5, and a plane at 7 times 10 to the 7.")


@figure("m1-04-reynolds-scale", size=(FULL, 1.9), alt=ALT)
def reynolds(c):
    def X(e):
        return (e - X0) * S
    h0, h1 = -0.08, -0.42
    c.polygon([(X(X0), h0), (X(0), h0), (X(0), h1), (X(X0), h1)], fill=tint("series3", 0.8), color=None)
    c.polygon([(X(3), h0), (X(X1), h0), (X(X1), h1), (X(3), h1)], fill=tint(DRAG, 0.8), color=None)
    hm = (h0 + h1) / 2
    c.text((X(-3), hm), "linear drag", pos="center", size="footnotesize", color="series3")
    c.text((X(1.5), hm), "neither", pos="center", size="footnotesize", color="muted")
    c.text((X(6), hm), "quadratic drag", pos="center", size="footnotesize", color=DRAG)
    c.path([(X(X0), 0), (X(X1) + 0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((X(X1) + 0.3, 0), "\\mathrm{Re}", pos="right", gap=2)
    for e in range(X0, X1 + 1):
        c.tick((X(e), 0), (0, 1), length=2.0)
    for e in range(X0, X1 + 1, 3):
        c.label((X(e), h1), "1" if e == 0 else f"10^{{{e}}}", pos="below", size="scriptsize", color="muted")
    for e, name, val, up, side in BODIES:
        c.point((X(e), 0), color="ink", r=2.0)
        q = (X(e), up)
        c.segment((X(e), 0.06), q, color="muted", width=style.CONSTR)
        if side == "right":   # beside the end of a short leader, under the label of its neighbour
            c.label(q, val, pos="right", size="footnotesize", gap=1.5)
            c.text((X(e), up + 0.28), name, pos="right", size="footnotesize")
            continue
        c.label(q, val, pos="above" + side, size="footnotesize", gap=1.5)
        c.text((X(e), up + 0.3), name, pos="above" + side, size="footnotesize")
