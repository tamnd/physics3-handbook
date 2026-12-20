"""M2, back matter, fig:m2-back-beats. The answer to Question 10 of the test "Are you ready?": cos(3.0 t) +
cos(3.2 t) = 2 cos(0.1 t) cos(3.1 t), from t = 0 to 63, with the slow factor +-2 cos(0.1 t) dashed. The sum is zero
where cos(0.1 t) = 0, at t = 5 pi = 15.7 and 15 pi = 47.1, so the loudness rises and falls every pi/0.1 = 31.4.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1 = 63.0
TS = np.linspace(0, T1, 2001)
SUM = np.cos(3.0 * TS) + np.cos(3.2 * TS)
assert np.allclose(SUM, 2 * np.cos(0.1 * TS) * np.cos(3.1 * TS), atol=1e-12)
ZEROS = [5 * math.pi, 15 * math.pi]

ALT = ("A graph against t from 0 to 63 of a fast oscillation whose size swells and shrinks. Two dashed curves, plus "
       "and minus 2 cos of 0.1 t, enclose it. The size is 2 at t equals 0, falls to zero near 15.7, is 2 again "
       "near 31.4, and falls to zero near 47.1.")


@figure("m2-back-beats", size=(FULL, 1.5), aspect="auto", alt=ALT)
def beats(c):
    f = ph.Frame(c, (0, T1), (-2.3, 2.3), box=(0, -1.0, 7.4, 1.0))
    f.axes("t", "x", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[-2, 0, 2], grid=False, xat=0)
    f.curve((TS, SUM), width=style.CONSTR)
    for s in (1, -1):
        f.curve((TS, s * 2 * np.cos(0.1 * TS)), color="ink", dash="dashed", width=style.CONSTR)
    for z in ZEROS:
        f.point(z, 0, hollow=True, r=2.4)
