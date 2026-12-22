"""F2, Chapter 7, fig:cov-r-zero. Dependence without correlation (_f2_07, sec:cov-misconceptions).

The 400 simulated pairs RZ of the module: delta_1 drawn from a normal distribution of standard deviation 1 and
delta_2 = delta_1^2. The points lie on a parabola through the origin; their correlation coefficient R_RZ is close to 0,
and the least-squares line through them, dashed, is flat. The asserts check the numbers of the text.
"""

import numpy as np

from _f2_07 import R_RZ, RZ

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X, Y = np.array([p[0] for p in RZ]), np.array([p[1] for p in RZ])
assert len(RZ) == 400 and np.allclose(Y, X * X) and abs(R_RZ) < 0.02
SLOPE = np.cov(X, Y, bias=True)[0, 1] / X.var()       # the least-squares line
ICPT = Y.mean() - SLOPE * X.mean()
assert abs(SLOPE) < 0.05 and abs(R_RZ - np.corrcoef(X, Y)[0, 1]) < 1e-9
assert X.min() > -3.5 and X.max() < 3.5 and Y.max() < 12

ALT = ("Axes of delta_1 from -3 to 3 and of delta_2 from 0 to 12. Four hundred dots lie on a U-shaped curve through "
       "the origin, crowded near the bottom and sparse up the arms. A dashed straight line runs flat across the "
       f"cloud at a height of about {ICPT:.0f}. A label reads r = {R_RZ:.3f}.")


@figure("f2-07-r-zero", size=(WIDE * 0.85, 2.3), alt=ALT)
def r_zero(c):
    f = ph.Frame(c, (-3.5, 3.5), (0, 12), box=(0, 0, 3.6, 2.2))
    f.axes(r"\delta_1", r"\delta_2", "", "", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 4, 8, 12), grid=False,
           over=0.12, yat=-3.5)
    for x, y in zip(X, Y, strict=True):
        f.point(x, y, color="accent", r=1.0)
    c.segment(f(-3.5, ICPT + SLOPE * -3.5), f(3.5, ICPT + SLOPE * 3.5), color="ink", width=style.CURVE,
              dash="dashed")
    c.label(f(1.4, 10.5), rf"r = {R_RZ:.3f}", pos="center", gap=0)
