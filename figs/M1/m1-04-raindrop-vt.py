"""M1, Chapter 4, fig:raindrop-vt. The terminal speed of water drops in still air against their diameter.

Data: the 34 values of Gunn and Kinzer 1949 (GK_D, GK_V of _m1_04), with error bars of 0.7 per cent (GK_REL). Models:
linear (Stokes) drag, v_t = (rho_w - rho) g d^2/(18 eta), which gives 0.30 m/s at 0.1 mm against 0.27 measured and
leaves the graph at 0.6 mm; and quadratic drag with C_D = 0.5, v_t = sqrt(4 rho_w g d/(3 rho C_D)), which gives
6.6 m/s at 2 mm against 6.49 measured. The data level off near 9.2 m/s.
"""

import math

from _m1_04 import DRAG, GK_D, GK_REL, GK_V, Frame, quad_v, stokes_v

from phb.figlib import WIDE, figure, style

X1, Y1 = 6.0, 10.0
assert abs(stokes_v(0.1) - 0.30) < 0.005 and abs(quad_v(2.0) - 6.59) < 0.01 and abs(stokes_v(1.0) - 30) < 0.1
assert 9.1 < max(GK_V) < 9.25


def d_at(fn, v):
    """The diameter (mm) at which the increasing model fn reaches the speed v."""
    lo, hi = 1e-3, X1 * 4
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fn(mid) < v else (lo, mid)
    return lo


ALT = ("A graph of the terminal speed of water drops in metres per second, from 0 to 10, against their diameter in "
       "millimetres, from 0 to 6. The 34 data points of Gunn and Kinzer rise steeply at first, then more slowly, and "
       "level off near 9.2 metres per second above 4 millimetres. Their error bars are about as small as the dots. A "
       "steep curve for linear (Stokes) drag rises off the graph before 1 millimetre. A curve for quadratic drag with "
       "a drag coefficient of 0.5 follows the data from about 1 to 3 millimetres and then rises above them.")


@figure("m1-04-raindrop-vt", size=(WIDE, 2.6), alt=ALT)
def raindrop(c):
    f = Frame(c, (0, X1), (0, Y1), (0, 0, 7.0, 4.2))
    f.axes(xlabel="d\\,(\\mathrm{mm})", ylabel="v_t\\,(\\mathrm{m/s})", xticks=[0, 1, 2, 3, 4, 5, 6],
           yticks=[0, 2, 4, 6, 8, 10])
    c.curve(f.fn(stokes_v, 0, d_at(stokes_v, Y1)), color="series3", width=style.CURVE, dash="dashed")
    c.curve(f.fn(quad_v, 0, d_at(quad_v, Y1)), color=DRAG, width=style.CURVE)
    c.curve([f(0, 9.2), f(X1, 9.2)], color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(X1, 9.2), "9.2", pos="right", size="footnotesize", color="muted")
    for d, v in zip(GK_D, GK_V):
        f.errbar(d, v, sy=GK_REL * v)
        f.point(d, v, r=1.4)
    c.text(f(0.62, 9.6), "Stokes", pos="right", size="footnotesize", color="series3")
    c.label(f(4.1, 8.3), "\\text{quadratic},\\ C_\\mathrm{D} = 0.5", pos="right", size="footnotesize", color=DRAG)
    c.text(f(5.9, 7.4), "Gunn and Kinzer 1949", pos="below left", size="footnotesize")
