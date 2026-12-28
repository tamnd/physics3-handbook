"""E3, Chapter 11, fig:fop-orders. The image of a grating of bars, built from some of its orders, computed.

A grating of equal bars, open (t = 1) for |x'| < d/4 and dark in the other half of each period, in coherent light.
Its orders have the fields c_0 = 1/2 and c_m = sin(m pi/2)/(m pi) (bar_c of _e3_11b): 1/pi at m = +-1, 0 at the
even orders, -1/(3 pi) at m = +-3. Each panel shows the image irradiance |sum over |m| <= M of c_m exp(-i 2 pi m
x/d)|^2 across three periods, x/d from -1.5 to 1.5, in units of the irradiance with no grating, on one vertical
scale from 0 to 1.4:
(a) order 0 only: the level 1/4, evenly lit;
(b) |m| <= 1: smooth bars with the period d, peaks (1/2 + 2/pi)^2 = 1.29;
(c) |m| <= 3: sharper bars, with the ringing up to 1.21 at the edges of each bar;
(d) all the orders: the grating itself, 1 on the bars and 0 between them.
Asserted: the level 0.25 of (a), the peak 1.29 of (b), the largest value 1.21 of (c), and that the sum up to
|m| = 401 matches the bars to 0.02 at 0.03 d or more from their edges.
"""

import math

import numpy as np

from _e3_11b import W, bar_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

XS = np.linspace(-1.5, 1.5, 1201)
MS = [range(0, 1), range(-1, 2), range(-3, 4)]
assert np.allclose(bar_image(XS, MS[0]), 0.25)
assert round(float(bar_image(XS, MS[1]).max()), 2) == 1.29 == round((0.5 + 2 / math.pi) ** 2, 2)
assert round(float(bar_image(XS, MS[2]).max()), 2) == 1.21
BARS = (np.abs(XS - np.round(XS)) < 0.25).astype(float)
_far = np.abs(np.abs(XS - np.round(XS)) - 0.25) > 0.03
assert np.abs(bar_image(XS, range(-401, 402)) - BARS)[_far].max() < 0.02
BOX = (0.0, 0.0, 3.6, 1.4)

ALT = ("Four graphs of the image of a grating of equal bars in coherent light, the irradiance against x over d "
       "from minus 1.5 to 1.5, three periods, all on one scale from 0 to 1.4. (a) Order 0 only: a flat line at "
       "0.25, evenly lit. (b) The orders up to m = 1: a smooth wave with one peak per period, peaks of 1.29 over "
       "the bars and zeros between them. (c) The orders up to m = 3: bars with steeper sides and small ripples, "
       "rising to 1.21 near their edges. (d) All the orders: the grating itself, a square wave between 0 and 1.")


@figure("e3-11-orders", size=(W(1.0), 3.0), panels=4, cols=2, share=True, alt=ALT)
def orders(a, b, c, d):
    caps = ["order 0 only", r"$|m| \le 1$", r"$|m| \le 3$", "all orders"]
    for k, (cv, cap) in enumerate(zip((a, b, c, d), caps, strict=True)):
        f = ph.Frame(cv, (-1.5, 1.5), (0, 1.4), box=BOX)
        f.axes("x/d", "I", xticks=[-1, 0, 1], yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.15))
        if k < 3:
            f.curve((XS, bar_image(XS, MS[k])), color="accent", width=style.CURVE)
        else:
            xs, ys = [-1.5], [0.0]
            for e in (-1.25, -0.75, -0.25, 0.25, 0.75, 1.25):
                xs += [e, e]
                ys += [ys[-1], 1.0 - ys[-1]]
            xs.append(1.5)
            ys.append(ys[-1])
            f.curve((np.array(xs), np.array(ys)), color="accent", width=style.CURVE)
        cv.caption = cap
