"""M2, Chapter 6, fig:weq-characteristics. The lines x - vt = const and x + vt = const in the x-t plane.

(a) The domain of dependence of a point (x_0, t_0): the two lines through it meet the axis t = 0 at x_0 - v t_0 and
x_0 + v t_0, and by d'Alembert's formula y(x_0, t_0) depends only on the start on that interval. (b) The range of
influence of a short piece of the string near x_1 at t = 0: the wedge between the lines that leave it, which grows at
v to each side. Thin grey lines are the two families of lines, the paths of f and of g.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs with the position x across and the time t up. Each is covered by two families of thin grey "
       "parallel lines, one rising to the right and one rising to the left. (a) A point at x 0, t 0 with two lines "
       "through it that go down to the x axis at x 0 minus v t 0 and x 0 plus v t 0. The triangle between them is "
       "shaded, and the interval on the axis is thick. (b) A short thick interval on the x axis near x 1, with a "
       "shaded wedge above it that widens upward between two lines.")

XR, TR = (-3.0, 3.0), (0.0, 2.2)


def family(c, f):
    """The lines x = s + v t and x = s - v t (v = 1 in the units of the drawing), cut to the window."""
    lo, hi = XR
    for s in np.arange(-6, 6.01, 0.6):
        for sign in (1, -1):
            ta, tb = sorted(((lo - s) / sign, (hi - s) / sign))
            t0, t1 = max(0.0, ta), min(TR[1], tb)
            if t1 > t0:
                c.segment(f(s + sign * t0, t0), f(s + sign * t1, t1), color="light", width=style.CONSTR)


@figure("m2-06-characteristics", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def characteristics(a, b):
    f = ph.Frame(a, XR, TR, box=(0, 0, 3.4, 2.2))
    f.axes("x", "t", xticks=(), yticks=(), grid=False, over=0.25)
    family(a, f)
    x0, t0 = 0.3, 1.5
    tri = [f(x0, t0), f(x0 - t0, 0), f(x0 + t0, 0)]
    a.region(tri, color="accent")
    a.segment(f(x0, t0), f(x0 - t0, 0), color="accent", width=style.VECTOR)
    a.segment(f(x0, t0), f(x0 + t0, 0), color="accent", width=style.VECTOR)
    a.segment(f(x0 - t0, 0), f(x0 + t0, 0), color="accent", width=2.2)
    a.point(f(x0, t0), color="accent", r=2.4)
    a.label(f(x0, t0), "(x_0, t_0)", pos="above", gap=3)
    a.label(f(x0 - t0, 0), "x_0 - vt_0", pos="below", gap=3)
    a.label(f(x0 + t0, 0), "x_0 + vt_0", pos="below", gap=3)
    a.caption = "what a point depends on"

    g = ph.Frame(b, XR, TR, box=(0, 0, 3.4, 2.2))
    g.axes("x", "t", xticks=(), yticks=(), grid=False, over=0.25)
    family(b, g)
    x1, d = -0.5, 0.3
    wedge = [g(x1 - d, 0), g(x1 + d, 0), g(x1 + d + TR[1], TR[1]), g(x1 - d - TR[1], TR[1])]
    b.region(wedge, color="accent")
    b.segment(g(x1 - d, 0), g(x1 - d - TR[1], TR[1]), color="accent", width=style.VECTOR)
    b.segment(g(x1 + d, 0), g(x1 + d + TR[1], TR[1]), color="accent", width=style.VECTOR)
    b.segment(g(x1 - d, 0), g(x1 + d, 0), color="accent", width=2.2)
    b.label(g(x1, 0), "x_1", pos="below", gap=3)
    b.caption = "what a piece reaches"
