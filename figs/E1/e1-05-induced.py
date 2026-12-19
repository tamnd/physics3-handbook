"""E1, Chapter 5, fig:cap-induced. The surface density induced on a grounded plane by a charge q at the height a,
eq:cap-induced, sigma(r) = -q a / (2 pi (r^2 + a^2)^(3/2)), drawn as |sigma| in units of its value under the
charge, q/(2 pi a^2): the curve 1/(1 + (r/a)^2)^(3/2), in the accent. The dashed ink curve is the part of the
induced charge inside the radius r, 1 - a/sqrt(r^2 + a^2) (the integral of eq:cap-induced-total up to r). It
reaches one half at r = sqrt(3) a, where the density has fallen to 1/8 of its value under the charge."""

import math

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A graph against r over a, from 0 to 4, with two curves. The induced surface density starts at 1 under "
       "the charge, falls smoothly, and is close to zero beyond r equal to 3a. The part of the induced charge "
       "inside the radius r, drawn dashed, starts at 0 and rises toward 1. At r equal to the square root of 3 "
       "times a, marked by a vertical line, the charge curve passes one half and the density is one eighth.")


def s(u):
    return 1 / (1 + u * u) ** 1.5


def inside(u):
    return 1 - 1 / math.sqrt(1 + u * u)


@figure("e1-05-induced", size=(WIDE, 2.0), alt=ALT)
def induced(c):
    f = ph.Frame(c, (0, 4), (0, 1.1), box=(0, 0, 6.0, 2.6))
    f.axes(r"r/a", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1.0], grid=False)
    r3 = math.sqrt(3)
    c.path([f(r3, 0), f(r3, 1.0)], color="muted", width=0.6, dash="dashed")
    c.label(f(r3, 1.0), r"r = \sqrt{3}\,a", pos="above")
    f.curve(s, 0, 4)
    c.label(f(0.55, s(0.55)), r"|\sigma|\,/\,(q/2\pi a^2)", pos="above right", color="accent")
    f.curve(inside, 0, 4, color="ink", dash="dashed", width=0.9)
    c.label(f(3.2, inside(3.2)), r"Q_\mathrm{inside}/q", pos="above")
    for y in (s(r3), inside(r3)):
        c.point(f(r3, y), color="ink")
    c.label(f(r3, s(r3)), r"\tfrac{1}{8}", pos="above right")
    c.label(f(r3, inside(r3)), r"\tfrac{1}{2}", pos="above left")
