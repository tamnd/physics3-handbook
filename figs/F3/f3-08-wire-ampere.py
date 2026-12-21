"""F3, Chapter 8, fig:ith-wire-ampere. The magnetic field of a long straight wire, inside and outside.

Panel (a): the end view of the wire (drawn in centimetres, to scale: radius 1.0 mm), with the current I = 10 A out of
the page, so that the circles of B about it run counterclockwise by the right-hand rule. The circles are at 1.25,
1.77, 2.5, 3.54 and 5.0 cm (each sqrt 2 times the one before); the circle at 5.0 cm is in the accent, with a radius
line s and the field B = mu0 I/(2 pi s) = 40.0 microtesla there. Panel (b): the size B of the field (mT) against the
distance s (mm) from 0 to 10 mm: B = mu0 I s/(2 pi a^2) inside, a straight line up to 2.0 mT at s = a, where the curl
is mu0 J (the inside of the wire is shaded grey); B = mu0 I/(2 pi s) outside, where the curl is zero. Asserted:
B(5.0 cm) = 4.00e-5 T; B(a) = 2.0e-3 T; J = I/(pi a^2) = 3.183e6 A/m^2; mu0 J = 4.000 T/m; the two formulas meet at
s = a; the curl (1/s) d(s B)/ds by central differences is mu0 J inside and zero outside.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MU0, I, A = 1.25663706127e-6, 10.0, 1.0e-3
J = I / (math.pi * A ** 2)


def bfield(s):
    """The size of B in tesla at the distance s in metres from the axis of the wire."""
    return MU0 * I * s / (2 * math.pi * A ** 2) if s <= A else MU0 * I / (2 * math.pi * s)


def curl(s, h=1e-8):
    return ((s + h) * bfield(s + h) - (s - h) * bfield(s - h)) / (2 * h * s)


assert round(bfield(0.05), 7) == 4.00e-5
assert round(bfield(A), 5) == 2.0e-3
assert round(J, -3) == 3.183e6
assert round(MU0 * J, 3) == 4.000
assert abs(MU0 * I * A / (2 * math.pi * A ** 2) - MU0 * I / (2 * math.pi * A)) < 1e-15
assert abs(curl(0.5e-3) - MU0 * J) < 1e-6 and abs(curl(4e-3)) < 1e-6

RADII = [5.0 * 2 ** (-k / 2) for k in range(4, -1, -1)]     # cm: 1.25 ... 5.0
TIPS = (100, 40, 160, 70, 115)                              # where the arrow sits on each circle, degrees

ALT = ("Two panels. (a) The end of a long straight wire, a small dot with a current of 10 A coming out of the page, "
       "with five circles of the magnetic field about it, running counterclockwise. The circle at 5.0 cm, drawn in "
       "the accent colour, has the field 40.0 microtesla. (b) A graph of the size of the field against the distance "
       "from the axis, 0 to 10 mm. Inside the wire, out to 1 mm, it is a straight line rising to 2.0 millitesla, "
       "where the curl is mu0 J; outside it falls as one over the distance, where the curl is zero.")


@figure("f3-08-wire-ampere", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def wire_ampere(a, b):
    for r, tip in zip(RADII, TIPS):
        last = r == RADII[-1]
        col, w = ("accent", style.CURVE) if last else ("muted", style.VECTOR)
        a.circle((0, 0), r, color=col, width=w)
        t = np.radians(np.linspace(tip - 8 / r, tip + 4 / r, 6))
        a.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color=col, width=w + 0.3, arrow="->")
    a.circle((0, 0), 0.1, color="ink", width=style.CONSTR, fill="ink")
    q = (5.0 * math.cos(math.radians(-35)), 5.0 * math.sin(math.radians(-35)))
    a.segment((0.15 * q[0] / 5, 0.15 * q[1] / 5), q, color="accent", width=style.CONSTR)
    a.label((0.6 * q[0], 0.6 * q[1]), "s", pos="above right", color="accent", gap=1.5)
    a.label((5.0 * math.cos(math.radians(40)), 5.0 * math.sin(math.radians(40))),
            "B = 40.0\\ \\mu\\mathrm{T}", pos="above right", color="accent", gap=2)
    a.text((0, -5.4), "$I = 10$ A, out of the page", pos="below", gap=2)
    a.caption = "circles of $\\mathbf{B}$ about the wire"

    g = ph.Frame(b, (0, 10), (0, 2.5), box=(0, 0, 3.6, 2.3))
    g.axes("s", "B", xunit="mm", yunit="mT", xticks=[0, 1, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1, 1.5, 2])
    b.region([g(0, 0), g(1, 0), g(1, 2.5), g(0, 2.5)], color="ink", k=0.88)
    g.curve(lambda s: 1e3 * bfield(s * 1e-3), 0, 1, n=2)
    g.curve(lambda s: 1e3 * bfield(s * 1e-3), 1, 10, n=300)
    b.helper(g(1, 0), g(1, 2.0))
    b.text(g(1.6, 2.35), "curl $= \\mu_0 J$", pos="right", gap=0)
    b.construction(g(0.5, 2.15), g(1.5, 2.33))
    b.text(g(4.5, 0.8), "curl $= 0$", pos="right", gap=0)
    b.caption = "the size of $\\mathbf{B}$ against $s$"
