"""M3, Chapter 5, fig:orb-stability. Effective potentials for the forces -1/r^2, -1/r^3 and -1/r^4 (n = -2, -3, -4),
each with the angular momentum of the circular orbit at r = 1 (units mu = k = 1, so l^2 = 1). For n = -2 the circle
is at a minimum, stable; for n = -3 the curve is flat, U_eff = 0; for n = -4 the circle is at a maximum, unstable."""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

CURVES = [(-2, lambda r: -1 / r + 1 / (2 * r * r), "series1"),
          (-3, lambda r: 0.0 * r, "series2"),
          (-4, lambda r: -1 / (3 * r**3) + 1 / (2 * r * r), "series3")]
assert abs(CURVES[2][1](1.0) - 1 / 6) < 1e-12 and abs(CURVES[0][1](1.0) + 0.5) < 1e-12
ALT = ("A graph of the effective potential against r from 0.4 to 3. One curve has a valley with its bottom at r = 1, "
       "marked stable. A flat line at zero is marked n = minus 3. A third curve rises from below to a hump with its top "
       "at r = 1, marked unstable, and falls slowly towards zero to the right.")


@figure("m3-05-stability", size=(3.6, 2.3), aspect="auto", alt=ALT)
def stability(a):
    y0, y1 = -0.7, 0.4
    f = ph.Frame(a, (0, 3.2), (y0, y1), box=(0, 0, 3.0, 2.0))
    f.axes("r", r"U_\mathrm{eff}", xticks=[0, 1, 2, 3], yticks=[-0.5, 0], xat=y0)
    for n, g, col in CURVES:
        xs = np.linspace(0.3, 3.2, 600)
        ys = np.array([g(x) for x in xs])
        m = (ys >= y0) & (ys <= y1)
        a.path(f.pts(xs[m], ys[m]), color=col, width=style.CURVE)
        f.point(1.0, g(1.0), color=col, r=2.2)
    a.label(f(3.15, CURVES[0][1](3.15)), "n = -2", pos="below left", color="series1", gap=3)
    a.label(f(2.9, 0.0), "n = -3", pos="below", color="series2", gap=3)
    a.label(f(2.2, CURVES[2][1](2.2)), "n = -4", pos="above right", color="series3", gap=3)
    a.text(f(1.0, -0.5), "stable", pos="below", gap=4, color="series1")
    a.text(f(1.0, 1 / 6), "unstable", pos="above", gap=4, color="series3")
