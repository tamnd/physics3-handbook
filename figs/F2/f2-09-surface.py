"""F2, Chapter 9, fig:lsq-surface. The sum of squares S(A, B) of the spring as contours (sec:lsq-least-squares).

S(A, B) = sum (SP_L - A - B SP_M)^2 over the plane of the intercept A (horizontal) and the slope B (vertical). The
contours at LEVELS (in 1e-6 m^2) are ellipses about the least-squares line (SP_A, SP_B), where S = SP_SUMSQ, tilted
because A and B are anticorrelated (SP_R < 0). The level SP_SUMSQ_ENDS is one of them: the line through the end points,
(SP_A_ENDS, SP_B_ENDS), a cross, lies on it. A note gives the levels from the inside out. The asserts check the
numbers of the caption, the tilt, and that every contour is a closed curve inside the frame.
"""

import numpy as np

from _f2_09 import SP_A, SP_A_ENDS, SP_B, SP_B_ENDS, SP_L, SP_M, SP_R, SP_SUMSQ, SP_SUMSQ_ENDS

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def S(a, b):
    return sum((y - a - b * m) ** 2 for m, y in zip(SP_M, SP_L))


XR, YR = (0.2455, 0.2575), (0.4705, 0.5035)
LEVELS = [7.0, round(SP_SUMSQ_ENDS * 1e6, 6), 15.0, 25.0]
assert abs(S(SP_A, SP_B) - SP_SUMSQ) < 1e-15 and SP_R < 0 and f"{SP_R:.2f}" == "-0.90"
assert (f"{SP_A:.4f}", f"{SP_B:.3f}", f"{SP_A_ENDS:.4f}", f"{SP_B_ENDS:.3f}") == ("0.2511", "0.487", "0.2510",
                                                                                 "0.490")
assert LEVELS[1] == 10.0 and abs(S(SP_A_ENDS, SP_B_ENDS) - SP_SUMSQ_ENDS) < 1e-15 and SP_SUMSQ < 7e-6
ARM = 0.05                                           # in, half the cross

ALT = ("A plot of the slope B in m/kg, with ticks from 0.475 to 0.500, against the intercept A in m, with ticks "
       "from 0.247 to 0.256, and four closed contour lines of S. A note at the top right gives their levels from the "
       "inside out: S = 7; 10; 15; 25 in units of 10^-6 m^2. The contours are nested ellipses about a common "
       "centre, tilted from the upper left to the lower right, so that a larger B goes with a smaller A. A dot at the "
       "centre, at A = 0.2511 m and B = 0.487 m/kg, is the least-squares line, where S = 5.9 x 10^-6 m^2. A cross at "
       "A = 0.2510 m and B = 0.490 m/kg, the line through the end points, lies on the second contour, S = 10.")


@figure("f2-09-surface", size=(WIDE, 2.8), alt=ALT)
def surface(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 3.0, 2.4))
    xt, yt = (0.247, 0.250, 0.253, 0.256), (0.475, 0.480, 0.485, 0.490, 0.495, 0.500)
    f.axes("A", "B", "m", "m/kg", xticks=xt, yticks=yt, xticklabels=[f"{v:.3f}" for v in xt],
           yticklabels=[f"{v:.3f}" for v in yt], grid=False, over=0.12)
    for lev in LEVELS:
        lines = ph.contour(S, (XR[0], XR[1], YR[0], YR[1]), lev * 1e-6, n=200)
        assert len(lines) == 1 and np.allclose(lines[0][0], lines[0][-1])
        pts = np.asarray(lines[0])
        assert XR[0] < pts[:, 0].min() and pts[:, 0].max() < XR[1] and YR[0] < pts[:, 1].min()
        assert pts[:, 1].max() < YR[1]
        c.path(f.pts(pts[:, 0], pts[:, 1]), color="ink", width=style.CTRL, closed=True)
    f.point(SP_A, SP_B, color="accent", r=2.0)
    p = f(SP_A_ENDS, SP_B_ENDS)
    c.segment(p + (-ARM, -ARM), p + (ARM, ARM), color="ink", width=style.VECTOR)
    c.segment(p + (-ARM, ARM), p + (ARM, -ARM), color="ink", width=style.VECTOR)
    levels = r";\ ".join(f"{v:g}" for v in LEVELS)
    c.label(f(XR[1], YR[1]), rf"S\ (10^{{-6}}\ \mathrm{{m^2}}) = {levels}", pos="below left", gap=0)
