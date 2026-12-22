"""E3, Chapter 1, fig:lit-edge-fringes. The light behind a straight edge, 650 nm, 2.0 m from the edge.

The irradiance relative to the open beam against the distance x from the geometric shadow, x > 0 on the lit side
(_e3_01.edge, from the Fresnel integrals). The ray model gives a sharp step (dashed). The wave gives a quarter of the
light at the edge of the shadow, a smooth fall into the shadow, and fringes on the lit side: the first, 1.37 times the
open beam, at x1 = 1.217 sqrt(lam L / 2) = 0.98 mm (asserted in _e3_01), then closer and weaker fringes.
"""

import numpy as np

from _e3_01 import I1, X1, edge
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = np.linspace(-2.0e-3, 5.0e-3, 1401)

ALT = ("A graph of the light behind a straight edge against the distance from the edge of the geometric shadow, from "
       "minus 2 to 5 millimetres. A dashed step goes from 0 in the shadow to 1 on the lit side. The solid curve rises "
       "smoothly from 0 deep in the shadow, passes 0.25 at the edge, overshoots to 1.37 at 0.98 millimetres, and then "
       "swings above and below 1 with closer and smaller fringes.")


@figure("e3-01-edge-fringes", size=(FULL * 0.8, 2.1), alt=ALT)
def fringes(c):
    f = ph.Frame(c, (-2.0, 5.0), (0.0, 1.5), box=(0.0, 0.0, 7.0, 3.0))
    f.axes("x", r"I/I_0", "mm", "", xticks=[-2, -1, 0, 1, 2, 3, 4, 5], yticks=[0, 0.25, 0.5, 1.0, 1.37], xat=0.0)
    f.curve(([-2.0, 0.0, 0.0, 5.0], [0.0, 0.0, 1.0, 1.0]), color="muted", width=style.VECTOR, dash="dashed")
    f.curve((XS * 1e3, edge(XS)))
    f.point(X1 * 1e3, I1, r"0.98\ \mathrm{mm}", pos="above right", color="accent")
    f.point(0.0, 0.25, None, color="accent")
    c.text(f(-1.0, 1.2), "shadow", pos="center")
