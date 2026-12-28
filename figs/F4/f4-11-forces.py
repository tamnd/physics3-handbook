"""F4, Chapter 11, fig:grn-forces. The forces at the bag, and the slope of the cord with its drop.

Drawn as a sketch, not to scale: the nails 4 units apart, the bag at x' = 1.4, the dip d = 0.8, so that the angles
show. (a) The two straight pieces, the pulls FT along them at the bag (accent arrows of length 0.9), the weight F
down (ink), the dip d and the lengths x' and L - x'. (b) The slope u' (u counted down): d/x' = 0.571 on the left and
-d/(L - x') = -0.308 on the right (asserted), with the drop F/FT = d/x' + d/(L - x') = 0.879 at x' as a double arrow.
"""

import numpy as np

from _f4_11 import bag, post

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LL, XP, D = 4.0, 1.4, 0.8
S1, S2 = D / XP, -D / (LL - XP)
assert [round(S1, 3), round(S2, 3), round(S1 - S2, 3)] == [0.571, -0.308, 0.879]

ALT = ("(a) A sketch of a cord between two posts, pulled down by a bag into two straight pieces. At the bag two "
       "highlighted arrows point back along the pieces, each the tension, and an arrow points down from the bag, the "
       "weight F. The dip d under the bag and the lengths x prime and L minus x prime are marked. (b) The slope of "
       "the cord against x: a level line at d over x prime to the left of the bag, a level line below zero at minus "
       "d over L minus x prime to the right, and a double arrow at the bag showing the drop F over the tension.")


@figure("f4-11-forces", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def forces(a, b):
    p = np.array([XP, -D])
    a.path([(0, 0), (LL, 0)], color="muted", width=style.CONSTR, dash="dashed")
    post(a, (0, 0), "left", h=0.25)
    post(a, (LL, 0), "right", h=0.25)
    a.path([(0, 0), p, (LL, 0)], color="ink", width=style.VECTOR)
    for q in ((0, 0), (LL, 0)):
        u = (np.array(q) - p) / np.hypot(*(np.array(q) - p))
        a.arrow(p, p + 0.9 * u, color="accent", width=style.CURVE)
        if q[0] > 0:
            a.label(p + 0.9 * u, "F_\\mathrm{T}", pos="above", size="small", gap=4)
        else:
            a.label(p + 1.1 * u, "F_\\mathrm{T}", pos="above right", size="small", gap=3)
    bag(a, p, s=0.22, drop=0.12)
    a.arrow(p + (0, -0.23), p + (0, -0.95), color="ink", width=style.CURVE)
    a.label(p + (0, -0.8), "F", pos="right", size="small", gap=4)
    a.path([(XP, 0), (XP, -D)], color="muted", width=style.CONSTR, dash="dashed")
    a.label((XP, -D / 2), "d", pos="left", size="small", gap=3)
    ph.dimension(a, (0, 0.35), (XP, 0.35), "x'")
    ph.dimension(a, (XP, 0.35), (LL, 0.35), "L - x'")
    a.caption = "the forces"

    f = ph.Frame(b, (0, LL), (-0.5, 0.75), box=(0, 0, 3.2, 1.9))
    f.axes("x", "u'", "", "", xticks=[0, XP, LL], xticklabels=["", "", "L"], yticks=[], grid=False, xat=0)
    f.curve(([0, XP], [S1, S1]), color="accent")
    f.curve(([XP, LL], [S2, S2]), color="accent")
    b.path([f(XP, S1), f(XP, S2)], color="muted", width=style.CONSTR, arrow="<->")
    b.label(f(XP, (S1 + S2) / 2 + 0.12), "F/F_\\mathrm{T}", pos="right", size="small", gap=4)
    b.label(f(XP, 0), "x'", pos="below left", size="small", gap=3)
    b.label(f(XP / 2, S1), "d/x'", pos="above", size="small", gap=3)
    b.label(f((XP + LL) / 2, S2), "-d/(L - x')", pos="below", size="small", gap=3)
    b.caption = "the slope"
