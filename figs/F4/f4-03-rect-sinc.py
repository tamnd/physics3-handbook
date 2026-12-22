"""F4, Chapter 3, fig:ftr-rect-sinc. The rectangle of ex:ftr-rectangle and its transform.

(a) A voltage of 1.0 V for 1.0 ms, from t = -0.5 ms to 0.5 ms (ink), against t from -1.5 ms to 1.5 ms. (b) Its
transform f~ = tau sinc(omega tau/2) in ms V (accent) against omega/2 pi from -4 kHz to 4 kHz: the peak 1.0 at 0,
the zeros at +-1, +-2 and +-3 kHz (hollow dots) and the first side lobes at +-x/pi kHz with x = 4.493409, the first
positive root of tan x = x, so at +-1.430 kHz, with the value sin x/x = -0.217234 (dots, asserted).
"""

import math

import numpy as np
from _f4_03 import bracket, sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X1 = bracket(lambda x: math.tan(x) - x, 4.0, 4.7)
assert round(X1, 6) == 4.493409
NU1 = X1 / math.pi
S1 = math.sin(X1) / X1
assert round(NU1, 3) == 1.430 and round(S1, 6) == -0.217234

ALT = ("(a) A graph of a rectangular pulse of height 1 volt from minus 0.5 to 0.5 milliseconds, zero outside. "
       "(b) A graph of its transform against the frequency from minus 4 to 4 kilohertz: a central peak of height 1 "
       "at 0 that crosses zero at plus and minus 1 kilohertz, then smaller ripples that cross zero at each whole "
       "kilohertz, marked by hollow dots. Dots mark the lowest points of the first ripples, at about minus 0.22 near "
       "plus and minus 1.4 kilohertz.")


@figure("f4-03-rect-sinc", size=(FULL, 1.9), panels=2, ratios=(0.8, 1.3), share=False, alt=ALT)
def rect_sinc(a, b):
    f = ph.Frame(a, (-1.5, 1.5), (0, 1.2), box=(0, 0, 2.0, 1.6))
    f.axes("t", "f", "ms", "V", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 1], grid=False)
    f.curve((np.array([-1.5, -0.5, -0.5, 0.5, 0.5, 1.5]), np.array([0, 0, 1, 1, 0, 0.0])), color="ink",
            width=style.CURVE)
    a.caption = "the pulse"

    g = ph.Frame(b, (-4, 4), (-0.3, 1.1), box=(0, 0, 3.0, 1.6))
    g.axes("\\nu", "\\tilde{f}", "kHz", "ms\\,V", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.5, 1], grid=False,
           xat=-0.3)
    b.path([g(-4, 0.0), g(4, 0.0)], color="muted", width=style.GRID)
    u = np.linspace(-4, 4, 1601)
    g.curve((u, sinc(math.pi * u)), color="accent", width=style.CURVE)
    for k in (-3, -2, -1, 1, 2, 3):
        g.point(k, 0.0, r=1.8, hollow=True)
    for s in (-1, 1):
        g.point(s * NU1, S1, r=1.8)
    b.caption = "its transform"
