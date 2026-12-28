"""F4, Chapter 10, fig:bsl-chain. The hanging chain as a drum head, eq:bsl-chain.

(a) Modes 1 and 2 of a chain L = 80 cm long, X = J_0(j_{0,k} sqrt(x/L)) with the height x up the page from 0 to 80 cm
and the swing across (1 at the lower end for both): mode 1 accent, mode 2 dashed, its still point at x = 0.190 L = 15.2
cm (asserted) as a dot, labelled 15.2 since the axis is in cm. The hook is a short bar at the top. (b) The same two
shapes against s = r/a = sqrt(x/L) from 0 to 1, J_0(2.4048 s) and J_0(5.5201 s), with the still point at s = 0.436
(asserted); the label of the dashed curve sits under its dip, at s = j_{1,1}/j_{0,2} = 0.694.
"""

import math

import numpy as np
from _f4_10 import jn, zero

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 80.0
J1, J2 = zero(0, 1), zero(0, 2)
XS = (J1 / J2) ** 2 * L
assert round(XS, 1) == 15.2 and round(J1 / J2, 3) == 0.436
X = np.linspace(0, L, 801)
S = np.linspace(0, 1, 401)
XM = zero(1, 1) / J2  # the dip of the dashed curve, where J_0' = -J_1 = 0

ALT = ("(a) Two shapes of a hanging chain, with the height from 0 to 80 centimetres up the page and the swing to the"
       " side. Mode 1, highlighted, swings most at the lower end and goes smoothly to zero at the hook. Mode 2, "
       "dashed, also swings most at the lower end, crosses the middle at 15.2 centimetres, marked with a dot, and "
       "bows out the other way above, back to zero at the hook. (b) The same two shapes against the distance from "
       "the centre of a drum head, from 0 to 1: they are the radial shapes of the two lowest round modes of the "
       "drum, with the crossing at 0.436.")


@figure("f4-10-chain", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.3), alt=ALT)
def chain(a, b):
    f = ph.Frame(a, (-1.1, 1.1), (0, 85), box=(0, 0, 1.8, 2.0))
    f.axes("", "x", "", "cm", xticks=[-1, 0, 1], yticks=[0, 20, 40, 60, 80], grid=False, yat=-1.1)
    a.path([f(0, 0), f(0, 80)], color="light", width=style.GRID)
    a.path([f(-0.35, 80), f(0.35, 80)], color="ink", width=style.CURVE)
    f.curve((jn(0, J1 * np.sqrt(X / L)), X), color="accent")
    f.curve((jn(0, J2 * np.sqrt(X / L)), X), color="ink", width=style.VECTOR, dash="dashed")
    f.point(0.0, XS, color="ink", r=1.8)
    a.label(f(0.0, XS), "15.2", pos="right", size="small", gap=3)
    a.label(f(float(jn(0, J1 * math.sqrt(0.5))), 40), "1", pos="right", size="small", gap=2.5, color="accent")
    a.label(f(float(jn(0, J2 * math.sqrt(0.5))), 40), "2", pos="left", size="small", gap=2.5)
    a.caption = "the chain"

    g = ph.Frame(b, (0, 1), (-0.75, 1.1), box=(0, 0, 2.6, 1.7))
    g.axes("r/a", "", "", "", xticks=[0, 0.5, 1], yticks=[-0.4, 0, 0.5, 1], grid=False, xat=-0.75)
    b.path([g(0, 0), g(1, 0)], color="light", width=style.GRID)
    g.curve((S, jn(0, J1 * S)), color="accent")
    g.curve((S, jn(0, J2 * S)), color="ink", width=style.VECTOR, dash="dashed")
    g.point(J1 / J2, 0.0, color="ink", r=1.8)
    b.label(g(J1 / J2, 0.0), "0.436", pos="below left", size="small", gap=2.5)
    b.label(g(0.6, float(jn(0, J1 * 0.6))), "J_0(2.4048\\,r/a)", pos="above right", size="small", gap=2,
            color="accent")
    b.label(g(XM, float(jn(0, J2 * XM))), "J_0(5.5201\\,r/a)", pos="below", size="small", gap=3)
    b.caption = "the drum"
