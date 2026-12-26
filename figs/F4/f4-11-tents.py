"""F4, Chapter 11, fig:grn-tents. The Green's function of the cord, the tent, and two bags as a sum of tents.

In units of L, drawn downward: G(x, x') = x_<(L - x_>)/L for a unit load. (a) The tents for x' = L/4, L/2 and 3L/4,
with corners at the depths 3/16, 1/4 and 3/16 (asserted), on the dotted parabola x'(L - x')/L. (b) Two equal bags,
at L/4 and 2L/3: the tents dashed and their sum in the accent, 0.271 under the first bag and 0.306 under the second
(asserted).
"""

import numpy as np

from _f4_11 import bag, post

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = np.linspace(0, 1, 401)


def tent(x, xp):
    return np.minimum(x, xp) * (1 - np.maximum(x, xp))


B2 = (0.25, 2 / 3)
both = lambda x: tent(x, B2[0]) + tent(x, B2[1])
assert [round(float(tent(x, x)), 4) for x in (0.25, 0.5, 0.75)] == [0.1875, 0.25, 0.1875]
assert [round(float(both(x)), 3) for x in B2] == [0.271, 0.306]

ALT = ("(a) Three tents hanging below a level line of length L, each two straight pieces that meet at a corner: under "
       "a load at a quarter, at the middle and at three quarters of the way. The corners lie on a dotted parabola, "
       "deepest at the middle. (b) Two bags at a quarter and two thirds of the way: the tent of each bag dashed, and "
       "the cord, highlighted, three straight pieces that are the sum of the two tents.")


def base(c):
    f = ph.Frame(c, (0, 1), (-0.32, 0.06), box=(0, 0, 2.4, 0.91))
    c.path([f(0, 0), f(1, 0)], color="muted", width=style.CONSTR)
    post(c, f(0, 0), "left")
    post(c, f(1, 0), "right")
    return f


@figure("f4-11-tents", size=(FULL, 1.5), panels=2, share=True, alt=ALT)
def tents(a, b):
    f = base(a)
    f.curve((XS, -XS * (1 - XS)), color="muted", width=style.CTRL, dash="dotted")
    for xp, name in ((0.25, "L/4"), (0.5, "L/2"), (0.75, "3L/4")):
        a.path([f(0, 0), f(xp, -float(tent(xp, xp))), f(1, 0)], color="accent", width=style.CURVE)
        a.label(f(xp, 0), name, pos="above", size="small", gap=3)
    a.caption = "one load at a time"

    g = base(b)
    for xp in B2:
        b.path([g(0, 0), g(xp, -float(tent(xp, xp))), g(1, 0)], color="ink", width=style.CTRL, dash="dashed")
    b.path([g(0, 0)] + [g(x, -float(both(x))) for x in B2] + [g(1, 0)], color="accent", width=style.CURVE)
    for xp, name in zip(B2, ("L/4", "2L/3")):
        bag(b, g(xp, -float(both(xp))))
        b.label(g(xp, 0), name, pos="above", size="small", gap=3)
    b.caption = "two bags"
