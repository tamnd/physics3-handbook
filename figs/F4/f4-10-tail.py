"""F4, Chapter 10, fig:bsl-tail. J_0 and its far form eq:bsl-large from x = 0 to 30, the start of the moving figure.

J_0 in accent and sqrt(2/(pi x)) cos(x - pi/4) dashed, cut below x = 0.16 where it passes 1.6, the top of the frame.
The dots at x = 5 are J_0(5) = -0.1776 (accent) and the form -0.1704 (hollow), asserted. The moving figure
interactive/bsl-tail starts at n = 0 and x = 5, as drawn here.
"""

import math

import numpy as np
from _f4_10 import far, jn

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 30, 1201)
XF = np.linspace(0.16, 30, 1200)
assert round(jn(0, 5.0), 4) == -0.1776 and round(float(far(0, 5.0)), 4) == -0.1704
assert 1.55 < float(far(0, 0.16)) < 1.65

ALT = ("Two curves from x = 0 to 30. The highlighted J0 starts at 1 and swings with a slowly shrinking height. The "
       "dashed far form comes down from above the frame near x = 0, crosses zero a little before J0 does, and from "
       "the first zero on lies almost on top of J0. Two dots at x = 5 mark the values -0.178 and -0.170.")


@figure("f4-10-tail", size=(WIDE, 1.9), alt=ALT)
def tail(c):
    f = ph.Frame(c, (0, 30), (-0.6, 1.6), box=(0, 0, 4.0, 1.7))
    f.axes("x", "", "", "", xticks=[0, 5, 10, 20, 30], yticks=[-0.5, 0, 0.5, 1], grid=False, xat=-0.6)
    c.path([f(0, 0), f(30, 0)], color="light", width=style.GRID)
    f.curve((X, jn(0, X)), color="accent")
    f.curve((XF, far(0, XF)), color="ink", width=style.VECTOR, dash="dashed")
    f.point(5, float(jn(0, 5.0)), color="accent", r=1.8)
    f.point(5, float(far(0, 5.0)), color="ink", hollow=True, r=2.2)
    c.label(f(1.0, float(jn(0, 1.0))), "J_0", pos="below left", size="small", gap=2, color="accent")
    c.label(f(0.5, float(far(0, 0.5))), "\\sqrt{2/(\\pi x)}\\,\\cos(x - \\pi/4)", pos="right", size="small", gap=3)
