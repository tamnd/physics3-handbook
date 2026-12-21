"""F3, Chapter 3, fig:itg-log-potential. The integrands of the potential of a long wire at d1 and d2 = 2 d1.

In units of 1/d1 against x/d1: 1/sqrt(x^2 + 1) and 1/sqrt(x^2 + 4), both falling as 1/x, and their difference, which
falls as 3/(2 x^3). The area of the difference from 0 to infinity is ln 2 = 0.693 (half of the ln(d2/d1) over the
whole line, asserted numerically); the areas of the two curves grow as ln X.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

x = np.linspace(0, 2000, 2000001)
diff = 1 / np.sqrt(x * x + 1) - 1 / np.sqrt(x * x + 4)
assert abs(np.trapezoid(diff, x) - math.log(2)) < 1e-6

ALT = ("A graph against x over d 1 from 0 to 10. Two curves fall slowly toward zero: the integrand at d 1, which "
       "starts at 1, and the integrand at d 2, which starts at 0.5 and lies below it. Both fall as one over x, and "
       "far out they are almost equal. A third curve, their difference, starts at 0.5 and falls fast to almost zero "
       "by x = 4; the area under it is shaded.")


@figure("f3-03-log-potential", size=(WIDE, 2.3), alt=ALT)
def logpot(c):
    f = ph.Frame(c, (0, 10), (0, 1.05), box=(0, 0, 3.0, 1.7))
    f.axes("x/d_1", "", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1.0], grid=False)
    g1 = lambda u: 1 / math.sqrt(u * u + 1)  # noqa: E731
    g2 = lambda u: 1 / math.sqrt(u * u + 4)  # noqa: E731
    pts = f.fn(lambda u: g1(u) - g2(u), 0, 10)
    c.region([f(0, 0), *pts, f(10, 0)], color="series3")
    f.curve(g1, 0, 10, color="series1", label="d_1", at=0.25, pos="above right")
    f.curve(g2, 0, 10, color="series2", label="d_2", at=0.1, pos="above right")
    f.curve(lambda u: g1(u) - g2(u), 0, 10, color="series3", label="\\text{difference}", at=0.2, pos="above right")
