"""F4, Chapter 6, fig:pde-curvature. The diffusion equation reads the curvature.

A profile u(x) = 1 + 0.08 x + 0.6 g(x + 2.4) - 0.6 g(x - 2.4), with g a Gaussian of width 0.7 (accent), on
-4 <= x <= 4. At the eleven points x = -4, -3.2, ..., 4 an arrow from the curve of length k u''(x) gives the rate
du/dt = D u'' (D = 1). The bump falls (arrow down at x = -2.4), the dip fills (arrow up at x = 2.4), and the straight
part near x = 0 stays (no arrow). The dashed curve is the exact profile after 2 D t = 0.3: each Gaussian widens to
sqrt(0.49 + 0.3) with the same area, and the line is unchanged. Asserted: at every point with an arrow, the later
profile moved the way the arrow points.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S, H, X0, DT2 = 0.7, 0.6, 2.4, 0.3


def u(x, s2=S * S):
    x = np.asarray(x, float)
    h = H * S / np.sqrt(s2)
    return 1 + 0.08 * x + h * np.exp(-(x + X0) ** 2 / (2 * s2)) - h * np.exp(-(x - X0) ** 2 / (2 * s2))


def upp(x):
    x = np.asarray(x, float)
    g = lambda d: (d * d / S ** 4 - 1 / S ** 2) * np.exp(-d * d / (2 * S * S))  # noqa: E731
    return H * g(x + X0) - H * g(x - X0)


X = np.linspace(-4, 4, 321)
XP = np.linspace(-4, 4, 11)
K = 0.28
R = K * upp(XP)
LATER = u(XP, S * S + DT2) - u(XP)
SHOW = np.abs(R) > 0.03
assert np.all(np.sign(LATER[SHOW]) == np.sign(R[SHOW]))
assert R[np.argmin(np.abs(XP + X0))] < 0 and R[np.argmin(np.abs(XP - X0))] > 0 and not SHOW[5]
assert abs(np.trapezoid(u(X, S * S + DT2) - u(X), X)) < 1e-3

ALT = ("A wavy curve u against x that rises slowly from left to right, with a bump on the left and a dip on the right. "
       "At eleven evenly spaced points, vertical arrows start on the curve. At the top of the bump the arrow points "
       "down, at the bottom of the dip it points up, and on the flanks short arrows point the other way. In the "
       "straight middle part there is no arrow. A dashed curve, a little later, has a lower and wider bump and a "
       "shallower and wider dip.")


@figure("f4-06-curvature", size=(FULL, 1.9), alt=ALT)
def curvature(c):
    f = ph.Frame(c, (-4.3, 4.3), (0.0, 2.0), box=(0, 0, 5.0, 1.75))
    c.path([f(-4.3, 0.15), f(4.5, 0.15)], color="ink", width=style.AXIS, arrow="->")
    c.label(f(4.5, 0.15), "x", pos="right", size="small", gap=2)
    f.curve((X, u(X, S * S + DT2)), color="muted", width=style.CURVE, dash=style.SERIES_DASH[1])
    f.curve((X, u(X)), color="accent", width=style.CURVE)
    for x, r, s in zip(XP, R, SHOW):
        y = float(u(x))
        if s:
            c.arrow(f(x, y), f(x, y + r), color="ink", width=style.VECTOR)
        else:
            f.point(x, y, r=1.6)
    c.text(f(-2.4, float(u(-2.4))), "the bump falls", pos="above", size="small", gap=4)
    c.text(f(2.4, float(u(2.4))), "the dip fills", pos="below", size="small", gap=4)
    c.text(f(0.0, float(u(0.0))), "straight: it stays", pos="above", size="small", gap=8)
    c.label(f(-4.0, float(u(-4.0))), "u", pos="left", size="small", gap=4)
