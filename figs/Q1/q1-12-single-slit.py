"""Q1, Chapter 12, fig:wpk-single-slit. A single slit, a sketch not to scale (inches). (a) Plane wave fronts come
from the left to a wall with an opening of width a = 0.3; beyond it the fronts are arcs, and two lines from the
opening at +-theta1 = 20 degrees reach a screen at x = 3.2, where the intensity sinc^2(pi y/y1), y1 = 3.2 tan(theta1),
is drawn to the right of the screen. (b) The momentum triangle: p along the axis, a second arrow of the same length
tilted up by theta1, and the vertical arrow p_y = p sin(theta1) from the first arrow up to the tip of the second,
eq:wpk-slit. The program checks the first zero of the pattern at the end of the line at theta1 and the length of p_y.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two drawings side by side. Drawing a: parallel vertical lines of a plane wave come from the left to a wall "
       "with a narrow opening of width a. To the right of the wall the waves spread out as arcs, and two lines from "
       "the opening make the angle theta 1 with the horizontal axis. On a screen at the far right a curve of the "
       "intensity has a tall central peak and small side peaks. Drawing b: an arrow p along the horizontal axis and a "
       "second arrow of the same length tilted up by theta 1, with a short vertical arrow p y from the first arrow up "
       "to the tip of the second.")

A, TH, XS = 0.3, math.radians(20), 3.2
Y1 = XS * math.tan(TH)
P = 1.9


def intensity(y):
    u = math.pi * y / Y1
    return 1.0 if u == 0 else (math.sin(u) / u) ** 2


assert intensity(Y1) < 1e-30 and 0.04 < intensity(1.4303 * Y1) < 0.05
assert abs(P * math.sin(TH) - 0.6498) < 1e-3


@figure("q1-12-single-slit", size=(FULL, 2.6), panels=2, share=True, ratios=(2.2, 1), alt=ALT)
def single_slit(a, b):
    for i in range(6):
        x = -1.9 + 0.3 * i
        a.path([(x, -1.0), (x, 1.0)], color="muted", width=style.CTRL)
    a.arrow((-1.95, 1.2), (-1.15, 1.2), color="ink", width=style.VECTOR, label="p", pos="above")
    for y0, y1 in ((A / 2, 1.5), (-1.5, -A / 2)):
        a.path([(0, y0), (0, y1)], color="ink", width=2.4)
    a.label((-0.05, 0), "a", pos="left", size="footnotesize", gap=2)
    for i in range(1, 8):
        r = 0.3 * i
        a.arc((0, 0), r, -40, 40, color="muted", width=style.CTRL)
    a.path([(0, 0), (XS, 0)], color="muted", width=style.CONSTR, dash="dotted")
    for s in (1, -1):
        a.path([(0, 0), (XS, s * Y1)], color="ink", width=style.CTRL, dash="dashed")
    a.angle((0, 0), (XS, 0), (XS, Y1), label=r"\theta_1", r=100)
    a.path([(XS, -1.7), (XS, 1.7)], color="ink", width=1.6)
    n = 400
    ys = [-1.7 + 3.4 * i / n for i in range(n + 1)]
    a.path([(XS + 0.08 + 0.8 * intensity(y), y) for y in ys], color="accent", width=style.CURVE)
    a.text((XS, -1.7), "screen", pos="below", size="footnotesize", gap=3)
    a.caption = "the slit and the pattern"
    b.arrow((0, 0), (P, 0), color="ink", width=style.VECTOR)
    b.label((P / 2, 0), "p", pos="below", size="footnotesize", gap=3)
    tip = (P * math.cos(TH), P * math.sin(TH))
    b.arrow((0, 0), tip, color="ink", width=style.VECTOR)
    b.label((tip[0] / 2, tip[1] / 2), "p", pos="above left", size="footnotesize", gap=3)
    b.arrow((tip[0], 0), tip, color="accent", width=style.VECTOR)
    b.label((tip[0], tip[1] / 2), "p_y", pos="right", size="footnotesize", gap=3)
    b.angle((0, 0), (P, 0), tip, label=r"\theta_1", r=36)
    b.caption = "the momenta"
