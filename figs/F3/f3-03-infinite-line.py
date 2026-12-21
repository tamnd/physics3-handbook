"""F3, Chapter 3, fig:itg-infinite-line. The field of a long charged wire from its elements.

(a) The wire on the x axis, the point P at the distance d = 1 above the origin, the element at x = 1.2 d and its
mirror at -1.2 d, with their fields at P. (b) The integrand d^3/(x^2 + d^2)^(3/2) of eq:itg-line-field against x/d;
the area from -5d to 5d is 5/sqrt(26) = 0.981 of the whole (asserted), the 98 percent of the text.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X, D = 1.2, 1.0
assert abs(5 / math.sqrt(26) - 0.981) < 5e-4

ALT = ("(a) A long horizontal wire with plus signs along it. A point P sits at the distance d above the middle of "
       "the wire. A short piece of the wire at the distance x to the right of the middle is shaded and labelled "
       "lambda d x; a line joins it to P, and at P an arrow points away from the piece, up and to the left. A second "
       "piece at the same distance to the left has the mirror arrow, up and to the right. The two sideways parts "
       "cancel and the upward parts add. (b) The integrand against x over d from -8 to 8: a bell that peaks at 1 at "
       "the middle and falls off on both sides. The area from -5 to 5 is shaded and labelled 98 percent.")


@figure("f3-03-infinite-line", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def line(a, b):
    a.segment((-2.4, 0), (2.4, 0), width=2.0)
    for x in np.arange(-2.2, 2.3, 0.4):
        a.label((x, 0), "+", pos="below", size="footnotesize", math=False)
    P = np.array([0.0, D])
    a.point(P, "P", pos="above")
    a.segment((0, 0), P, color="muted", width=style.CTRL, dash="dashed")
    a.label((0, D / 2), "d", pos="left")
    for s, col in ((1, "accent"), (-1, "muted")):
        e = np.array([s * X, 0.0])
        a.polygon([e + (-0.09, -0.05), e + (0.09, -0.05), e + (0.09, 0.05), e + (-0.09, 0.05)], fill=col,
                  color=col)
        a.segment(e, P, color="muted", width=style.CONSTR)
        u = (P - e) / np.linalg.norm(P - e)
        a.arrow(P, P + 0.75 * u, color=col, width=style.VECTOR)
    a.label((X, 0.05), "\\lambda\\,\\mathrm{d}x", pos="above right")
    a.label((X, -0.35), "x", pos="below")
    a.label((-X, -0.35), "-x", pos="below")
    a.caption = "the wire and two elements"

    f = ph.Frame(b, (-8, 8), (0, 1.1), box=(0, 0, 2.6, 1.5))
    f.axes("x/d", "", "", "", xticks=[-8, -5, 0, 5, 8], yticks=[0, 1], grid=False, yat=0)
    bell = lambda x: (1 + x * x) ** -1.5  # noqa: E731
    b.region([f(-5, 0), *f.fn(bell, -5, 5, 300), f(5, 0)])
    f.curve(bell, -8, 8, n=400)
    b.label(f(2.6, 0.25), "98\\%", pos="right")
    b.caption = "the integrand"
