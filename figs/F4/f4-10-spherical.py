"""F4, Chapter 10, fig:bsl-spherical. The spherical Bessel functions j_0, j_1 and j_2 from x = 0 to 15.

j_0 in accent, j_1 and j_2 in ink, thinner (sj() of _f4_10b). The bounds +1/x and -1/x are dashed, from where they
enter the frame. The zeros of j_0 below 15 are pi, 2 pi, 3 pi and 4 pi (dots on the axis). j_0 is labelled on its
first fall, j_1 under its first trough, j_2 near its first peak; the bounds are labelled near the right end, where the
curves stay inside them.
"""

import math

import numpy as np
from _f4_10b import sj

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 15, 751)
XB = np.linspace(1 / 1.1, 15, 400)
XL = np.linspace(2.0, 15, 300)
assert abs(sj(0, math.pi)) < 1e-12 and 0.43 < sj(1, 2.08) < 0.44 and 0.30 < sj(2, 3.34) < 0.31

ALT = ("Three curves from x = 0 to 15 that swing about zero. The highlighted j0 starts at 1 and crosses zero at pi, "
       "2 pi, 3 pi and 4 pi, marked by dots. j1 and j2 start at 0, stay flat near the start and reach their first "
       "peaks, about 0.44 and 0.31, further out. Two dashed curves, plus and minus 1 over x, close in on the swings "
       "from above and below.")


@figure("f4-10-spherical", size=(WIDE, 2.0), alt=ALT)
def spherical(c):
    f = ph.Frame(c, (0, 15), (-0.5, 1.1), box=(0, 0, 4.0, 1.8))
    f.axes("x", "", "", "", xticks=[0, 5, 10, 15], yticks=[-0.5, 0, 0.5, 1], grid=False, xat=-0.5)
    c.path([f(0, 0), f(15, 0)], color="light", width=style.GRID)
    f.curve((XB, 1 / XB), color="muted", width=style.CTRL, dash="dashed")
    f.curve((XL, -1 / XL), color="muted", width=style.CTRL, dash="dashed")
    f.curve((X, sj(2, X)), color="ink", width=style.CTRL)
    f.curve((X, sj(1, X)), color="ink", width=style.VECTOR)
    f.curve((X, sj(0, X)), color="accent")
    for k in (1, 2, 3, 4):
        f.point(k * math.pi, 0.0, color="accent", r=1.5)
    c.label(f(1.55, sj(0, 1.55)), "j_0", pos="left", size="small", gap=2, color="accent")
    c.label(f(5.95, sj(1, 5.95)), "j_1", pos="below", size="small", gap=3)
    c.label(f(3.6, sj(2, 3.6)), "j_2", pos="above right", size="small", gap=2)
    c.label(f(13.5, 1 / 13.5), "1/x", pos="above", size="small", gap=2)
    c.label(f(13.5, -1 / 13.5), "-1/x", pos="below", size="small", gap=2)
