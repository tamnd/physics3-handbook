"""F3, Chapter 3, fig:itg-exr-pendulum. The integrand of K for a swing of 90 degrees (exr:itg-pendulum).

k = sin 45 degrees, and the integrand 1/sqrt(1 - k^2 sin^2 phi) rises from 1 at phi = 0 to sqrt 2 = 1.414 at pi/2.
The five values at phi = 0, pi/8, ..., pi/2 give Simpson's 1.8537806 with 4 strips; K = 1.8540747 (asserted).
"""

import math

import numpy as np
from _f3_03 import simpson

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K2 = 0.5


def g(p):
    return 1 / np.sqrt(1 - K2 * np.sin(np.asarray(p, float)) ** 2)


assert abs(simpson(g, 0, math.pi / 2, 4) - 1.8537806) < 5e-8
assert abs(simpson(g, 0, math.pi / 2, 2) - 1.8412392) < 5e-8
assert abs(simpson(g, 0, math.pi / 2, 512) - 1.8540747) < 5e-8

ALT = ("A graph against phi from 0 to pi over 2. A curve starts at 1 at phi = 0, rises slowly and then faster, and "
       "ends at about 1.41 at pi over 2. Five dots sit on it at phi = 0, pi over 8, pi over 4, 3 pi over 8 and pi over "
       "2. A dashed level line at the height 1 is the integrand for a small swing.")


@figure("f3-03-exr-pendulum", size=(WIDE, 2.2), alt=ALT)
def pend(c):
    f = ph.Frame(c, (0, 1.7), (0, 1.6), box=(0, 0, 3.0, 1.6))
    q = math.pi / 8
    f.axes("\\varphi", "", "", "", xticks=[0, q, 2 * q, 3 * q, 4 * q], yticks=[0, 0.5, 1.0, 1.5],
           xticklabels=["0", "\\pi/8", "\\pi/4", "3\\pi/8", "\\pi/2"], grid=False)
    c.segment(f(0, 1), f(math.pi / 2, 1), color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda p: float(g(p)), 0, math.pi / 2)
    for k in range(5):
        f.point(k * q, float(g(k * q)), r=2.2)
