"""F4, Chapter 6, fig:pde-slab. Conservation in a slab, and the flux down the slope.

(a) A tube with the slab between x and x + dx (accent tint), the flux J(x) in at the left face and J(x + dx) out at the
right face (arrows), the faces as ellipses of the area A. (b) A Gaussian profile u = exp(-x^2/2) (accent) and the flux
J = -D du/dx = D x exp(-x^2/2) at x = -2.5, ..., 2.5 in steps of 0.5 as horizontal arrows under the axis, of length in
proportion to J; the largest at x = +-1, where the slope is steepest (asserted).
"""

import numpy as np
from _f4_06 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = np.arange(-2.5, 2.51, 0.5)
JS = XS * gauss(XS, 1.0)
assert abs(XS[int(np.argmax(JS))] - 1.0) < 1e-12 and abs(XS[int(np.argmin(JS))] + 1.0) < 1e-12
X = np.linspace(-3, 3, 301)

ALT = ("(a) A long tube drawn from the side. A thin slice of it is shaded, with its left face at x and its right face at "
       "x plus delta x. An arrow labelled J of x enters the left face, and an arrow labelled J of x plus delta x leaves "
       "the right face. (b) A bell-shaped profile of the concentration u against x. Under the axis, small horizontal "
       "arrows point away from the centre on both sides, longest under the steepest parts of the bell and zero at its "
       "top.")


def ellipse(c, x, h, w=0.22, **kw):
    t = np.linspace(0, 2 * np.pi, 97)
    c.path(np.stack([x + w * np.cos(t), h * np.sin(t)], 1), **kw)


@figure("f4-06-slab", size=(FULL, 1.75), panels=2, ratios=(1.2, 1.3), share=False, alt=ALT)
def slab(a, b):
    a.view(-0.3, 6.9, -1.3, 1.5)
    h = 0.7
    a.region([(2.5, -h), (3.5, -h), (3.5, h), (2.5, h)], color="accent", k=0.8)
    for y in (-h, h):
        a.path([(0.0, y), (6.6, y)], color="ink", width=style.VECTOR)
    for x in (2.5, 3.5):
        ellipse(a, x, h, color="ink", width=style.CTRL)
    a.arrow((0.6, 0.0), (2.2, 0.0), color="ink", width=style.VECTOR)
    a.arrow((3.8, 0.0), (5.6, 0.0), color="ink", width=style.VECTOR)
    a.label((1.3, 0.0), "J(x)", pos="above", size="small", gap=3)
    a.label((5.0, 0.0), "J(x + \\Delta x)", pos="above", size="small", gap=3)
    a.label((2.5, -h), "x", pos="below", size="small", gap=3)
    a.label((3.5, -h), "x + \\Delta x", pos="below right", size="small", gap=3)
    a.caption = "a slab of the tube"

    f = ph.Frame(b, (-3, 3), (-0.45, 1.1), box=(0, 0, 2.6, 1.3))
    b.path([f(-3, 0), f(3.15, 0)], color="ink", width=style.AXIS, arrow="->")
    b.label(f(3.15, 0), "x", pos="right", size="small", gap=2)
    f.curve((X, gauss(X, 1.0)), color="accent", width=style.CURVE)
    b.label(f(-1.2, float(gauss(-1.2, 1.0))), "u", pos="above left", size="small", gap=3)
    k = 0.7
    for x, j in zip(XS, JS):
        if abs(j) > 1e-9:
            b.arrow(f(x, -0.2), f(x + k * j, -0.2), color="ink", width=style.VECTOR)
    b.label(f(2.5, -0.2), "J", pos="right", size="small", gap=6)
    b.caption = "the flux down the slope"
