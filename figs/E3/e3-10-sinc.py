"""E3, Chapter 10, fig:dif-sinc. The single-slit pattern of eq:dif-slit, I/I_0 = (sin beta / beta)^2, against
beta/pi from -3.5 to 3.5 (ticks at the whole numbers, where the zeros lie).
(a) On a linear scale, 0 to 1.
(b) The same on a scale ten times taller, 0 to 0.1; the central band runs off the top. The first two side bands
    have their tops at beta/pi = 1.4303 and 2.4590, where tan(beta) = beta, with the heights 0.0472 and 0.0165
    (asserted; printed as 0.047 and 0.016 at 1.430 and 2.459, on the right). Dotted lines at beta/pi = 1.5 and
    2.5, the middles between the zeros, drawn up to the curve, show that the tops lie a little inside them.
"""

import math

import numpy as np

from _e3_10 import W, side_maxima, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

XR = 3.5
TOPS = side_maxima(2)
HT = [sinc2(math.pi * x) for x in TOPS]
assert [round(x, 4) for x in TOPS] == [1.4303, 2.4590] and [round(h, 4) for h in HT] == [0.0472, 0.0165]
assert [round(x, 3) for x in TOPS] == [1.430, 2.459] and [round(h, 3) for h in HT] == [0.047, 0.016]
assert all(m - 0.5 < x < m for x, m in zip(TOPS, (1.5, 2.5)))
XT = [-3, -2, -1, 0, 1, 2, 3]
BOX = (0.0, 0.0, 2.25, 1.45)

ALT = ("Two graphs of the single-slit pattern against beta over pi from minus 3.5 to 3.5. (a) On a linear scale from "
       "0 to 1: a tall central band that reaches 1 at the middle and falls to zero at minus 1 and 1, with small "
       "side bands between the next zeros at the whole numbers. (b) The same on a scale ten times taller, from 0 "
       "to 0.1: the central band runs off the top, and the side bands come into view. The first side band reaches "
       "0.047 at 1.430 and the second 0.016 at 2.459; dotted lines at 1.5 and 2.5 show that these tops lie a "
       "little inside the middles between the zeros.")


@figure("e3-10-sinc", size=(W(1.0), 2.0), panels=2, share=False, alt=ALT)
def sinc_fig(a, b):
    xs = np.linspace(-XR, XR, 1401)
    ys = sinc2(math.pi * xs)
    # ------------------------------------------------------------------------------------- (a) linear
    f = ph.Frame(a, (-XR, XR), (0, 1.0), box=BOX)
    f.axes(r"\beta/\pi", r"I/I_0", xticks=XT, yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.12))
    f.curve((xs, ys), color="accent", width=style.CURVE)
    a.caption = "linear"
    # ------------------------------------------------------------------------------------- (b) ten times taller
    top = 0.1
    g = ph.Frame(b, (-XR, XR), (0, top), box=BOX)
    g.axes(r"\beta/\pi", r"I/I_0", xticks=XT, yticks=[0, 0.05, 0.1], grid=False, over=(0.2, 0.12))
    for side in (-1, 1):
        m = (side * xs > 0.5) & (ys <= top)
        g.curve((xs[m], ys[m]), color="accent", width=style.CURVE)
    for mid in (1.5, 2.5):
        b.segment(g(mid, 0), g(mid, sinc2(math.pi * mid)), color="muted", width=style.CONSTR, dash="dotted")
    for x, h, txt in zip(TOPS, HT, ("0.047", "0.016")):
        b.point(g(x, h), r=1.6)
        b.label(g(x, h), txt, pos="above", gap=3)
    b.caption = "ten times taller"
