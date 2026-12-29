"""E2, Chapter 7, fig:nse-bandwidth. The power gain |H|^2 = 1/(1 + (f/f_c)^2) of an RC low-pass with R = 10 kohm and
C = 10 nF, f_c = 1/(2 pi R C) = 1.59 kHz, on a linear scale from 0 to 8 kHz, and the ideal band of the same height to
B_n = (pi/2) f_c = 1/(4 R C) = 2.50 kHz (eq:nse-rc-bandwidth), which has the same area under it from 0 to infinity.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, C = 1e4, 10e-9
FC = 1 / (2 * math.pi * R * C)
BN = 1 / (4 * R * C)
assert abs(FC - 1591.5) < 0.1 and abs(BN - 2500) < 1e-9 and abs(BN - math.pi / 2 * FC) < 1e-6
F_END = 8000


def h2(f: float) -> float:
    return 1 / (1 + (f / FC) ** 2)


ALT = ("A graph of the power gain of an RC low-pass against the frequency, from 0 to 8 kilohertz on a linear scale. "
       "The curve starts at 1, passes one half at the corner f c, 1.59 kilohertz, and falls slowly towards zero, "
       "with a long tail. The area under it is shaded. A dashed rectangle of height 1 ends at B n, 2.50 kilohertz, "
       "which is pi over 2 times f c: it has the same area as the curve.")


@figure("e2-07-bandwidth", size=(FULL, 1.9), alt=ALT)
def bandwidth(c):
    f = ph.Frame(c, (0, 8), (0, 1.15), box=(0, 0, 4.0, 1.5))
    f.axes("f", r"|H|^2", "kHz", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"],
           grid=False)
    pts = [f(x / 1000, h2(x)) for x in range(0, F_END + 1, 40)]
    c.region([f(0, 0)] + pts + [f(8, 0)], color="accent", k=0.85)
    c.path(pts, color="accent", width=style.CURVE)
    c.path([f(0, 1), f(BN / 1000, 1), f(BN / 1000, 0)], color="ink", dash="dashed", width=style.VECTOR)
    c.path([f(FC / 1000, 0), f(FC / 1000, 0.5)], color="muted", width=style.CONSTR)
    f.point(FC / 1000, 0.5, r=1.5, color="accent")
    c.label(f(FC / 1000, 0.5), r"f_\mathrm{c}", pos="above right", size="footnotesize", gap=3)
    c.label(f(BN / 1000, 1), r"B_\mathrm{n} = 2.50\ \mathrm{kHz}", pos="right", size="footnotesize", gap=4)
