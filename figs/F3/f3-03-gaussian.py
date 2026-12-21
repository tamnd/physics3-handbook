"""F3, Chapter 3, fig:itg-gaussian. The Gaussian e^(-x^2), with the area from 0 to 2 shaded.

The whole area is sqrt(pi) = 1.7725 and the area from 0 to 2 is 0.8820814 (both asserted numerically), the integral
of ex:itg-three-rules.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

x = np.linspace(-10, 10, 2000001)
assert abs(np.trapezoid(np.exp(-x * x), x) - 1.7725) < 5e-5
y = np.linspace(0, 2, 200001)
assert abs(np.trapezoid(np.exp(-y * y), y) - 0.8820814) < 1e-7

ALT = ("A graph of e to the minus x squared against x from -3 to 3: a bell with its peak 1 at x = 0, falling to "
       "almost zero by x = 2 on each side. The area under the bell from x = 0 to x = 2 is shaded.")


@figure("f3-03-gaussian", size=(WIDE, 1.9), alt=ALT)
def gauss(c):
    f = ph.Frame(c, (-3, 3), (0, 1.1), box=(0, 0, 3.0, 1.3))
    f.axes("x", "", "", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False, yat=0)
    bell = lambda u: math.exp(-u * u)  # noqa: E731
    c.region([f(0, 0), *f.fn(bell, 0, 2, 200), f(2, 0)])
    f.curve(bell, -3, 3, label="e^{-x^2}", at=0.62, pos="above right")
