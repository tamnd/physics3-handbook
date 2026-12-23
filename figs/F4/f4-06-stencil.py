"""F4, Chapter 6, fig:pde-stencil. The second difference and the five-point Laplacian.

(a) The parabola u = 0.3 + 0.35 x^2 (accent) on -1.6 <= x <= 1.6 with the grid points x = -1, 0, 1 (h = 1, dots), the
chord through the outer two points (dashed), and the gap h^2 u''/2 = 0.35 between the chord and the middle point
(asserted: (u(-1) - 2 u(0) + u(1))/h^2 = u'' = 0.7 exactly); the weights 1, -2, 1 below the points. (b) A square
grid of 5 x 5 points with spacing h, the point P with the weight -4 (accent) and its neighbours E, W, N and S with
the weight 1 (ink).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def u(x):
    return 0.3 + 0.35 * np.asarray(x, float) ** 2


assert abs(float(u(-1) - 2 * u(0) + u(1)) - 0.7) < 1e-12
X = np.linspace(-1.6, 1.6, 161)

ALT = ("(a) A parabola opening upwards with three dots on it, at the grid points i minus 1, i and i plus 1, a "
       "spacing h apart. A dashed chord joins the outer two dots and passes above the middle one; a bar marks the "
       "gap, one half h squared times the second derivative. The weights 1, minus 2 and 1 stand below the points. "
       "(b) A square grid of lines. A highlighted point P in the middle carries the weight minus 4, and its four "
       "neighbours E, W, N and S, one spacing h away, carry the weight 1.")


@figure("f4-06-stencil", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def stencil(a, b):
    f = ph.Frame(a, (-1.8, 1.8), (0, 1.3), box=(0, 0, 2.2, 1.4))
    a.path([f(-1.8, 0), f(1.8, 0)], color="ink", width=style.AXIS)
    f.curve((X, u(X)), color="accent", width=style.CURVE)
    a.path([f(-1, float(u(-1))), f(1, float(u(1)))], color="ink", width=style.CTRL, dash="dashed")
    a.path([f(0, float(u(0))), f(0, float(u(1)))], color="ink", width=style.VECTOR)
    a.label(f(0, 0.475), "\\tfrac{1}{2}h^2u''", pos="right", size="small", gap=3)
    for x, w, n in ((-1, "1", "i-1"), (0, "-2", "i"), (1, "1", "i+1")):
        f.point(x, float(u(x)), r=2.0)
        a.path([f(x, 0), f(x, float(u(x)))], color="muted", width=style.CONSTR, dash="dotted")
        a.label(f(x, 0), n, pos="below", size="small", gap=3)
        a.label(f(x, float(u(x))), w, pos="above left" if x < 0 else ("below" if x == 0 else "above right"),
                size="small", gap=3)
    a.caption = "the second difference"

    g = ph.Frame(b, (-2, 2), (-2, 2), box=(0, 0, 1.5, 1.5))
    for k in range(-2, 3):
        b.path([g(k, -2), g(k, 2)], color="light", width=style.GRID)
        b.path([g(-2, k), g(2, k)], color="light", width=style.GRID)
    for (x, y), n in (((1, 0), "\\mathrm{E}"), ((-1, 0), "\\mathrm{W}"), ((0, 1), "\\mathrm{N}"),
                      ((0, -1), "\\mathrm{S}")):
        b.path([g(0, 0), g(x, y)], color="ink", width=style.VECTOR)
        g.point(x, y, r=2.2)
        b.label(g(x, y), n + "\\;1", pos="above right", size="small", gap=2)
    g.point(0, 0, r=2.6, color="accent")
    b.label(g(0, 0), "\\mathrm{P}\\;{-4}", pos="below right", size="small", gap=2, color="accent")
    b.brace(g(1, -2), g(2, -2), "h")
    b.caption = "the five-point Laplacian"
