"""F3, Chapter 3, fig:itg-rules. The midpoint, trapezoid and Simpson rules on one pair of strips.

The curve f(x) = 1.2 + 0.5 sin(2.2 x - 0.6) on [0, 2], with two strips of the width h = 1. (a) Rectangles with the
height at the middles 0.5 and 1.5. (b) Chords between the values at 0, 1 and 2. (c) The parabola through these three
values. Simpson's area is (2M + T)/3 with M and T on one strip of the width 2 (asserted), as the text says.
"""


import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def f(x):
    return 1.2 + 0.5 * np.sin(2.2 * np.asarray(x, float) - 0.6)


X = np.array([0.0, 1.0, 2.0])
Y = f(X)
PAR = np.polyfit(X, Y, 2)
S = (Y[0] + 4 * Y[1] + Y[2]) / 3
M2, T2 = 2 * float(f(1.0)), (Y[0] + Y[2])
assert abs(S - (2 * M2 + T2) / 3) < 1e-12
assert abs(float(np.trapezoid(np.polyval(PAR, np.linspace(0, 2, 20001)), np.linspace(0, 2, 20001))) - S) < 1e-8

ALT = ("Three graphs side by side of the same wavy curve over two strips, from x = 0 to 2. (a) Two shaded "
       "rectangles, each as tall as the curve at the middle of its strip, marked by a dot. (b) Two shaded "
       "trapezoids whose tops are straight lines between the dots on the curve at 0, 1 and 2. (c) A shaded region "
       "under one dashed parabola through the same three dots, which follows the curve closely.")


@figure("f3-03-rules", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def rules(a, b, c):
    for k, cv in enumerate((a, b, c)):
        fr = ph.Frame(cv, (0, 2.1), (0, 1.9), box=(0, 0, 1.55, 1.3))
        fr.axes("x", "", "", "", xticks=[0, 1, 2], yticks=[], grid=False)
        if k == 0:
            for m in (0.5, 1.5):
                cv.region([fr(m - 0.5, 0), fr(m + 0.5, 0), fr(m + 0.5, f(m)), fr(m - 0.5, f(m))], edge="muted",
                          width=style.CONSTR)
                fr.point(m, float(f(m)))
            cv.caption = "midpoint"
        elif k == 1:
            cv.region([fr(0, 0), *fr.pts(X, Y), fr(2, 0)], edge="muted", width=style.CONSTR)
            cv.helper(fr(1, 0), fr(1, Y[1]))
            for x, y in zip(X, Y, strict=True):
                fr.point(x, y)
            cv.caption = "trapezoid"
        else:
            pts = fr.fn(lambda x: float(np.polyval(PAR, x)), 0, 2)
            cv.region([fr(0, 0), *pts, fr(2, 0)])
            cv.path(pts, color="muted", width=style.VECTOR, dash="dashed")
            for x, y in zip(X, Y, strict=True):
                fr.point(x, y)
            cv.caption = "Simpson"
        fr.curve(lambda x: float(f(x)), 0, 2)
