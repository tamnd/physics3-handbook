"""E1, Chapter 8, fig:bsv-helmholtz-spacing. The field on the axis of two equal coils of radius R at z = -d/2 and
z = +d/2, eq:bsv-two-coils, in units of mu0 N I/R, against z/R, for d = R/2, R and 3R/2. Each coil gives
(1/2)/(1 + (z -+ d/2)^2)^(3/2) in these units (loop_axis/2). At d = R the centre value is 8/5^(3/2) = 0.7155
(assert, eq:bsv-helmholtz-centre), the second derivative at the centre is zero (assert, a central difference to 1e-5),
and the field stays within 1 percent of the centre value for |z| < 0.314R (assert, found by bisection; the four-power
estimate of the text gives 0.31R). At d = R/2 the centre is a maximum and at d = 3R/2 a minimum (assert)."""

import numpy as np
from _e1_08 import loop_axis

from _e1_02 import Frame
from phb.figlib import WIDE, figure, style


def pair(z, d):
    """The field on the axis of the pair with spacing d, in units of mu0 N I/R (R = 1)."""
    return 0.5 * (loop_axis(z - d / 2) + loop_axis(z + d / 2))


B0 = float(pair(0.0, 1.0))
assert abs(B0 - 8 / 5**1.5) < 1e-12 and abs(B0 - 0.7155) < 5e-5
H = 1e-3
assert abs(float(pair(H, 1.0) - 2 * pair(0.0, 1.0) + pair(-H, 1.0)) / H**2) < 1e-5
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if float(pair(mid, 1.0)) > 0.99 * B0 else (lo, mid)
Z1 = lo
assert abs(Z1 - 0.314) < 0.001, Z1
assert float(pair(0.2, 0.5)) < float(pair(0.0, 0.5))
assert float(pair(0.2, 1.5)) > float(pair(0.0, 1.5))
ZS = np.linspace(-2.0, 2.0, 401)

ALT = ("A graph of the field on the axis of two equal coils against z over R from minus 2 to 2, for three spacings. "
       "For a spacing of half the radius the curve is one tall peak. For a spacing of one and a half radii it has two "
       "low humps with a dip at the centre. For a spacing equal to the radius the top is flat, at 0.72, and a shaded "
       "band from minus 0.31 to 0.31 marks where it stays within 1 percent of its centre value.")


@figure("e1-08-helmholtz-spacing", size=(WIDE, 2.2), alt=ALT)
def spacing(c):
    f = Frame(c, (-2, 2), (0, 1.0), (0, 0, 4.0, 2.0))
    f.axes(r"z/R", r"B\,/\,(\mu_0 N I/R)", xticks=(-2, -1, 0, 1, 2), yticks=(0, 0.25, 0.5, 0.75, 1))
    c.region([f(-Z1, 0.0), f(Z1, 0.0), f(Z1, 1.0), f(-Z1, 1.0)], "accent", k=0.88)
    f.curve(ZS, pair(ZS, 0.5), color="ink", width=style.CTRL)
    f.curve(ZS, pair(ZS, 1.5), color="ink", width=style.CTRL, dash="dashed")
    f.curve(ZS, pair(ZS, 1.0), color="accent")
    c.label(f(0.3, float(pair(0.3, 0.5))), r"d = R/2", pos="above right", gap=3)
    c.label(f(0.0, float(pair(0.0, 1.0))), r"d = R", pos="above", color="accent", gap=3, halo=True)
    c.label(f(1.3, float(pair(1.3, 1.5))), r"d = 3R/2", pos="above right", gap=4)
    c.text(f(0.0, 0.12), "1 percent", pos="center", size="small", color="accent")
