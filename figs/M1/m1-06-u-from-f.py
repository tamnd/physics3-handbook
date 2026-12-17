"""M1, Chapter 6, fig:u-from-f. (a) A potential energy U(x) = x^4/2 - x^2 + 0.3 x (any units) with tangents at three
points. (b) The force F_x = -dU/dx, which is zero where U has a minimum or a maximum."""

import numpy as np
from _m1_06 import Frame

from phb.figlib import FULL, figure, style


def U(x):
    return 0.5 * x ** 4 - x * x + 0.3 * x


def dU(x):
    return 2 * x ** 3 - 2 * x + 0.3


ALT = ("Two graphs one above the other share the x axis. Top: a potential energy curve with two wells and a hump "
       "between them, with short tangent lines at three points. Bottom: the force, minus the slope of the top curve. "
       "It crosses zero right below the two minima and the maximum of the top curve, and it is negative where the top "
       "curve rises.")


@figure("m1-06-u-from-f", size=(FULL, 3.2), alt=ALT)
def slope(c):
    xr = (-1.6, 1.6)
    top = Frame(c, xr, (-0.9, 1.0), (0, 3.4, 9.0, 6.4))
    top.axes(xlabel="x", ylabel=r"U", xticks=(), yticks=(), grid=False, xat=0.0, yat=0.0)
    c.curve(top.fn(U, -1.55, 1.55))
    for x in (-1.25, 0.45, 1.2):
        s, h = dU(x), 0.22
        c.segment(top(x - h, U(x) - s * h), top(x + h, U(x) + s * h), color="ink", width=style.VECTOR)
        c.point(top(x, U(x)))
    bot = Frame(c, xr, (-3.0, 3.0), (0, 0, 9.0, 2.8))
    bot.axes(xlabel="x", ylabel=r"F_x", xticks=(), yticks=(), grid=False, xat=0.0,
             yat=0.0)
    c.curve(bot.fn(lambda x: -dU(x), -1.4, 1.4), color="accent", width=style.VECTOR)

    roots = sorted(r.real for r in np.roots([2, 0, -2, 0.3]) if abs(r.imag) < 1e-12)
    for r in roots:
        c.helper(top(r, U(r)), bot(r, 0))
        c.point(bot(r, 0), hollow=True)
    c.text((-0.6, 6.4), "(a)", pos="right")
    c.text((-0.6, 2.8), "(b)", pos="right")
