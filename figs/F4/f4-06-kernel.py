"""F4, Chapter 6, fig:pde-kernel. The heat kernel, and a band of dye as a sum of kernels.

A food dye in gelatine, D = 4.0e-10 m^2/s, at 1 h, 1 day and 3 days. (a) The kernel G(x, t) = exp(-x^2/(4Dt)) /
sqrt(4 pi D t) in 1/mm on -30 mm <= x <= 30 mm, with the widths sqrt(2Dt) = 1.6971, 8.3138 and 14.400 mm and the
peaks 0.23507, 0.047985 and 0.027705 per mm (asserted); the area 1 (asserted on -80 to 80 mm). (b) The band
u0 for |x| < a = 2 mm (dashed) and u/u0 = (erf((a - x)/(2 sqrt(Dt))) + erf((a + x)/(2 sqrt(Dt))))/2 at the same
times; the centre 0.76141, 0.19011 and 0.11046 (asserted), and the same profile from a sum of 400 kernels (asserted).
"""

import math

import numpy as np
from _f4_06 import D_DYE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T3 = (3600.0, 86400.0, 3 * 86400.0)
X = np.linspace(-30, 30, 601)
XW = np.linspace(-80, 80, 3201)
ERF = np.vectorize(math.erf)


def kernel(x, t):
    s2 = 2 * D_DYE * t * 1e6                     # mm^2
    return np.exp(-np.asarray(x) ** 2 / (2 * s2)) / math.sqrt(2 * math.pi * s2)


def band(x, t, a=2.0):
    q = 2 * math.sqrt(D_DYE * t * 1e6)
    return 0.5 * (ERF((a - x) / q) + ERF((a + x) / q))


SIG = [math.sqrt(2 * D_DYE * t) * 1e3 for t in T3]
assert [round(s, 4) for s in SIG] == [1.6971, 8.3138, 14.4]
PEAK = [float(kernel(0.0, t)) for t in T3]
assert [round(PEAK[0], 5), round(PEAK[1], 6), round(PEAK[2], 6)] == [0.23507, 0.047985, 0.027705]
assert all(abs(np.trapezoid(kernel(XW, t), XW) - 1) < 1e-6 for t in T3)
CEN = [float(band(0.0, t)) for t in T3]
assert [round(c, 5) for c in CEN] == [0.76141, 0.19011, 0.11046]
_y = np.linspace(-2, 2, 401)
_sum = np.array([np.trapezoid(kernel(x - _y, T3[1]), _y) for x in (0.0, 5.0, 12.0)])
assert np.allclose(_sum, band(np.array([0.0, 5.0, 12.0]), T3[1]), atol=1e-6)

ALT = ("(a) Three bell curves of the kernel against position from minus 30 to 30 millimetres. After an hour it is a "
       "tall narrow spike about 0.24 per millimetre high; after a day (highlighted) it is about 0.05 high and 8 "
       "millimetres wide; after three days it is lower and wider still. (b) A dashed box of height 1 from minus 2 to "
       "2 millimetres marks the band at the start. After an hour it is a rounded box about 0.76 high; after a day "
       "(highlighted) a low bell about 0.19 high; after three days a lower and wider bell about 0.11 high.")


@figure("f4-06-kernel", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def kernel_fig(a, b):
    f = ph.Frame(a, (-30, 30), (0, 0.25), box=(0, 0, 2.2, 1.5))
    f.axes("x", "G", "mm", "1/mm", xticks=[-30, -15, 0, 15, 30], yticks=[0, 0.1, 0.2], grid=False, yat=-30)
    for k, t in enumerate(T3):
        f.curve((X, kernel(X, t)), color="accent" if k == 1 else "ink",
                width=style.CURVE if k == 1 else style.VECTOR)
    a.text(f(2.0, 0.2), "1 hour", pos="right", size="small", gap=3)
    a.text(f(9.0, float(kernel(9.0, T3[1]))), "1 day", pos="above right", size="small", gap=3, color="accent")
    a.text(f(19.0, float(kernel(19.0, T3[2]))), "3 days", pos="above right", size="small", gap=3)
    a.caption = "the kernel"

    g = ph.Frame(b, (-30, 30), (0, 1.1), box=(0, 0, 2.2, 1.5))
    g.axes("x", "u/u_0", "mm", "", xticks=[-30, -15, 0, 15, 30], yticks=[0, 0.5, 1], grid=False, yat=-30)
    g.curve((np.array([-30, -2, -2, 2, 2, 30.0]), np.array([0, 0, 1, 1, 0, 0.0])), color="muted",
            width=style.CTRL, dash="dashed")
    for k, t in enumerate(T3):
        g.curve((X, band(X, t)), color="accent" if k == 1 else "ink",
                width=style.CURVE if k == 1 else style.VECTOR)
    b.text(g(3.0, float(band(3.0, T3[0]))), "1 hour", pos="right", size="small", gap=4)
    b.text(g(9.0, float(band(9.0, T3[1]))), "1 day", pos="above right", size="small", gap=3, color="accent")
    b.text(g(20.0, float(band(20.0, T3[2]))), "3 days", pos="above right", size="small", gap=3)
    b.caption = "a band as a sum of kernels"
