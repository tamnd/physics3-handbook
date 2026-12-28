"""Q2, Chapter 2, fig:sst-ramp. The state number 8 of an electron in a box of 2 nm with a floor that rises to 6 eV, by
_q2_02.level, and the height of its waves by eq:sst-slow, proportional to (E - U)^(-1/4) (ex:sst-ramp, asserted).
"""

import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import grid, level  # noqa: E402

XS = grid(0, 2, 1600)
E, YS = level(lambda x: 3 * x, 8, XS)
TOPS = [abs(y) for p, y, q in zip(YS, YS[1:], YS[2:]) if abs(y) >= abs(p) and abs(y) > abs(q)]
assert (f"{E:.2f}", len(TOPS), f"{TOPS[-1] / TOPS[0]:.2f}") == ("9.14", 8, "1.25")
SIGN = 1 if YS[10] > 0 else -1
PSI = [SIGN * y for y in YS]
AT = max(range(1, 300), key=lambda i: PSI[i])                       # the first bump fixes the scale of the envelope
SCALE = PSI[AT] * (E - 3 * XS[AT]) ** 0.25
ALT = ("Two parts above each other over the box from 0 to 2 nanometres. Below, the potential energy rises in a "
       "straight line from 0 to 6 electronvolts, under a line at the energy 9.14. Above, a wave with eight bumps. "
       "From left to right its bumps get wider and higher. Two dashed curves touch the bumps from above and below.")


@figure("q2-02-ramp", size=(WIDE, 3.2), alt=ALT)
def ramp(c):
    low = ph.Frame(c, (0, 2), (0, 11), box=(0, 0, 7.6, 2.0))
    low.axes("x", "U", "nm", "eV", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 5, 10], over=(0.2, 0.1))
    c.region([low(0, 0), low(2, 6), low(2, 0)], color="muted", k=0.75)
    low.curve(lambda x: 3 * x, n=2, color="ink")
    c.segment(low(0, E), low(2, E), color="accent", width=style.VECTOR)
    c.label(low(2, E), "E", pos="right", color="accent", gap=4)
    g = ph.Frame(c, (0, 2), (-1.5, 1.5), box=(0, 2.7, 7.6, 5.7))
    c.segment(g(0, 0), g(2, 0), color="ink", width=style.AXIS)
    for x in (0, 2):
        c.segment(g(x, -1.5), g(x, 1.5), color="ink", width=style.VECTOR)
    for s in (-1, 1):
        g.curve(lambda x, s=s: s * SCALE * (E - 3 * x) ** -0.25, color="ink", dash="dashed", width=style.VECTOR)
    g.curve((XS[::2], PSI[::2]), color="accent")
    c.label(g(0, 0), r"\psi", pos="left", gap=5)
