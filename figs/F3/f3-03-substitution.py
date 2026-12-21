"""F3, Chapter 3, fig:itg-substitution. The quarter period of a spring before and after x = A sin(theta).

(a) The integrand 1/v = 1/(omega sqrt(A^2 - x^2)) in units of 1/(omega A) against x/A: 1 at x = 0, and it grows
without limit at x = A (drawn up to 5, at x/A = 0.980). (b) In theta, the integrand is the constant 1/omega, and the
area is the rectangle pi/2 by 1/omega. Both areas equal pi/2 in their units (asserted for (a) by the substitution
u = 1 - cos, numerically).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YMAX = 5.0
UMAX = math.sqrt(1 - 1 / YMAX ** 2)
th = np.linspace(0, math.pi / 2, 200001)
assert abs(np.trapezoid(np.cos(th) / np.cos(th), th) - math.pi / 2) < 1e-12
assert abs(math.asin(UMAX) + math.acos(UMAX) - math.pi / 2) < 1e-12

ALT = ("Two graphs. (a) One over v, in units of one over omega A, against x over A from 0 to 1. The curve starts at "
       "1 and rises slowly, then shoots up without limit as x over A nears 1. The area under it is shaded and "
       "labelled t one quarter. (b) The same integrand in the variable theta, in units of one over omega, against "
       "theta from 0 to pi over 2: a flat line at the height 1, with a shaded rectangle under it.")


@figure("f3-03-substitution", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def sub(a, b):
    f = ph.Frame(a, (0, 1.05), (0, YMAX), box=(0, 0, 2.3, 1.6))
    f.axes("x/A", "1/v", "", "", xticks=[0, 0.5, 1.0], yticks=[0, 1, 2, 3, 4, 5], grid=False)
    pts = f.fn(lambda u: 1 / math.sqrt(1 - u * u), 0, UMAX, 300)
    a.region([f(0, 0), *pts, f(UMAX, 0)])
    a.path(pts, color="accent", width=style.CURVE)
    a.segment(f(1, 0), f(1, YMAX), color="muted", width=style.CTRL, dash="dashed")
    a.label(f(0.45, 0.5), "t_{1/4}")
    a.caption = "before the substitution"

    g = ph.Frame(b, (0, 1.8), (0, YMAX), box=(0, 0, 2.3, 1.6))
    g.axes("\\theta", "", "", "", xticks=[0, math.pi / 4, math.pi / 2], yticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["0", "\\pi/4", "\\pi/2"], grid=False)
    b.region([g(0, 0), g(math.pi / 2, 0), g(math.pi / 2, 1), g(0, 1)])
    b.segment(g(0, 1), g(math.pi / 2, 1), color="accent", width=style.CURVE)
    b.label(g(math.pi / 2, 1), "1/\\omega", pos="above right")
    b.label(g(0.78, 0.5), "t_{1/4}")
    b.caption = "after the substitution"
