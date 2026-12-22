"""F4, Chapter 4, fig:dlt-sinc. The cut-off integral of e^(ikx) over |k| < K tends to 2 pi delta(x).

(a) 2 sin(Kx)/x for K = 5, 10 and 20 (series1 to series3), against x from -2 to 2, with the peaks 2K = 10, 20 and 40.
(b) Its running area from -infinity to x over 2 pi, 1/2 + Si(Kx)/pi, where Si is the sine integral, computed by the
trapezoid rule; Si(200) is within 0.005 of pi/2 (asserted), so the whole area is 2 pi.
"""

import math

import numpy as np
from _f4_04 import running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

KS = (5, 10, 20)
U = np.linspace(0, 200, 2000001)
SI = running(U, np.sinc(U / math.pi))
assert abs(SI[-1] - math.pi / 2) < 5e-3


def si(z):
    z = np.asarray(z, float)
    return np.sign(z) * np.interp(abs(z), U, SI)


X = np.linspace(-2, 2, 4001)

ALT = ("(a) Three curves against x from minus 2 to 2, each with a tall central peak at 0 and ripples on both sides "
       "that swing above and below zero: the peaks are 10, 20 and 40, and the larger the peak, the faster the "
       "ripples. (b) Their running areas in units of 2 pi: three curves that rise from 0 to 1 around x equals 0 "
       "with small wiggles, the steepest for the tallest peak.")


@figure("f4-04-sinc", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def sinc(a, b):
    f = ph.Frame(a, (-2, 2), (-10, 42), box=(0, 0, 2.3, 1.6))
    f.axes("x", "2\\sin(Kx)/x", xticks=[-2, -1, 0, 1, 2], yticks=[0, 20, 40], grid=False, xat=-10)
    a.path([f(-2, 0.0), f(2, 0.0)], color="muted", width=style.GRID)
    g = ph.Frame(b, (-2, 2), (0, 1.2), box=(0, 0, 2.3, 1.6))
    g.axes("x", "\\text{area}/2\\pi", xticks=[-2, -1, 0, 1, 2], yticks=[0, 0.5, 1], grid=False)
    for i, k in enumerate(KS):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        f.curve((X, 2 * k * np.sinc(k * X / math.pi)), color=col, width=style.VECTOR, dash=dash)
        g.curve((X, 0.5 + si(k * X) / math.pi), color=col, width=style.CURVE, dash=dash)
    for k, (x, y, pos) in zip(KS, ((0.35, 10.0, "right"), (-0.12, 20.0, "left"), (0.12, 40.0, "right")), strict=True):
        a.label(f(x, y), f"K = {k}", pos=pos, size="small")
    a.caption = "the cut-off integral"
    b.caption = "its running area over $2\\pi$"
