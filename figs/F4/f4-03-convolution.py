"""F4, Chapter 3, fig:ftr-convolution. Two rectangles convolved make a triangle.

(a) The rectangle of length tau and height 1 on |t| < tau/2 (ink) and a copy shifted by 0.4 tau (accent); their
overlap from -0.1 tau to 0.5 tau (shaded) has the area 0.6 tau. (b) The convolution, the overlap against the shift
t/tau: the triangle tau (1 - |t|/tau) from -1 to 1 (ink), with the point (0.4, 0.6) (dot); a Riemann sum of the
convolution matches the triangle to 1e-3 (asserted). (c) The transforms divided by tau and by tau^2, against
omega tau/2 pi from -3 to 3: sinc(pi x) of the rectangle (ink) and sinc^2(pi x) of the triangle (accent).
"""

import math

import numpy as np
from _f4_03 import rect, sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = 0.4
DT = 1e-4
TT = np.arange(-2, 2, DT)
for s in (-0.7, 0.0, 0.4, 0.95):
    ov = float(np.sum(rect(TT) * rect(TT - s)) * DT)
    assert abs(ov - max(0.0, 1 - abs(s))) < 1e-3
assert abs((0.5 - (S - 0.5)) - 0.6) < 1e-12

ALT = ("(a) Two rectangles of height 1 that overlap: a dark one centred at 0 and a coloured one shifted to the "
       "right by 0.4; the overlap is shaded. (b) A triangle from minus 1 to 1 with its peak 1 at 0, and a dot on its "
       "right side at 0.4. (c) Two curves against the frequency from minus 3 to 3: a dark one with a central peak "
       "and ripples that go below zero, and a coloured one, its square, that stays at or above zero.")


def box(lo, hi):
    return np.array([lo - 0.5, lo, lo, hi, hi, hi + 0.5]), np.array([0, 0, 1, 1, 0, 0.0])


@figure("f4-03-convolution", size=(FULL, 1.8), panels=3, share=False, alt=ALT)
def convolution(a, b, c):
    f = ph.Frame(a, (-1.2, 1.5), (0, 1.25), box=(0, 0, 1.9, 1.5))
    f.axes("t/\\tau", "", xticks=[-0.5, 0, 0.5, 1], yticks=[0, 1], grid=False)
    a.region([f(S - 0.5, 0), f(0.5, 0), f(0.5, 1), f(S - 0.5, 1)], color="accent", k=0.75)
    xs, ys = box(-0.5, 0.5)
    f.curve((np.clip(xs, -1.2, 1.5), ys), color="ink", width=style.CURVE)
    xs, ys = box(S - 0.5, S + 0.5)
    f.curve((np.clip(xs, -1.2, 1.5), ys), color="accent", width=style.CURVE)
    a.caption = "a shift of $0.4\\tau$"

    g = ph.Frame(b, (-1.5, 1.5), (0, 1.15), box=(0, 0, 1.9, 1.5))
    g.axes("t/\\tau", "", xticks=[-1, 0.4, 1], yticks=[0, 0.6, 1], grid=False)
    g.curve((np.array([-1.5, -1, 0, 1, 1.5]), np.array([0, 0, 1, 0, 0.0])), color="ink", width=style.CURVE)
    g.point(S, 1 - S, r=1.8)
    b.caption = "the overlap"

    h = ph.Frame(c, (-3, 3), (-0.3, 1.1), box=(0, 0, 1.9, 1.5))
    h.axes("\\omega\\tau/2\\pi", "", xticks=[-3, -2, -1, 0, 1, 2, 3],
            xticklabels=["", "-2", "", "0", "", "2", ""], yticks=[0, 1], grid=False, xat=-0.3)
    c.path([h(-3, 0.0), h(3, 0.0)], color="muted", width=style.GRID)
    u = np.linspace(-3, 3, 1201)
    h.curve((u, sinc(math.pi * u)), color="ink", width=style.CURVE)
    h.curve((u, sinc(math.pi * u) ** 2), color="accent", width=style.CURVE)
    c.caption = "the transforms"
