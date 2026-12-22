"""F4, Chapter 4, fig:dlt-flux. The flux of grad(1/r) through every sphere round the origin is -4 pi.

(a) The field -r_hat/r^2 in a plane through the origin, drawn as arrows on the circles r = 1 and r = 2 (dashed), 12
on each; an arrow on r = 1 has the length 0.6 and one on r = 2 the length 0.15, four times shorter (asserted). (b)
The flux -4 pi R^2/R^2 = -4 pi = -12.566 (asserted) against R from 0.2 to 3 (accent), a horizontal line, with a
dashed zero line.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L1 = 0.6
L2 = L1 / 2 ** 2
assert abs(L1 / L2 - 4) < 1e-12 and round(-4 * math.pi, 3) == -12.566

ALT = ("(a) A dot at the origin and two dashed circles round it, of radius 1 and 2, with twelve arrows on each "
       "pointing inward toward the dot; the arrows on the outer circle are four times shorter. (b) A graph of the "
       "flux against the radius from 0 to 3: a horizontal line at minus 12.566.")


@figure("f4-04-flux", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def flux(a, b):
    a.view(-2.5, 2.5, -2.5, 2.5)
    for r, ln in ((1.0, L1), (2.0, L2)):
        a.circle((0, 0), r, color="muted", width=style.CTRL, dash="dashed")
        for k in range(12):
            u = np.array([math.cos(k * math.pi / 6 + 0.26), math.sin(k * math.pi / 6 + 0.26)])
            a.arrow(tuple(r * u), tuple((r - ln) * u), color="accent", width=style.VECTOR)
    a.point((0, 0), r=1.8)
    a.label((1.0 * math.cos(-0.8), 1.0 * math.sin(-0.8)), "r = 1", pos="below right", size="small")
    a.label((2.0 * math.cos(-0.8), 2.0 * math.sin(-0.8)), "r = 2", pos="below right", size="small")
    a.caption = "the field $-\\hat{\\mathbf{r}}/r^2$"

    f = ph.Frame(b, (0, 3), (-14, 2), box=(0, 0, 2.4, 1.6))
    f.axes("R", "\\Phi", xticks=[0, 1, 2, 3], yticks=[-12, -8, -4, 0], grid=False, xat=-14)
    b.path([f(0, 0.0), f(3, 0.0)], color="muted", width=style.CTRL, dash="dashed")
    f.curve((np.array([0.2, 3.0]), np.array([-4 * math.pi] * 2)), color="accent", width=style.CURVE)
    b.label(f(1.6, -4 * math.pi), "-4\\pi = -12.566", pos="above", size="small")
    b.caption = "the flux through a sphere"
