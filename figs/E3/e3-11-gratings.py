"""E3, Chapter 11, fig:fop-gratings. Two gratings with the period d and their dots in the far field, computed.

Each row: at the left the transmission t against x'/d over three periods; at the right the dots as stems against
the order m from -5 to 5, the irradiance in units of the middle dot, I/I_0.

(a) A cosine grating, t = 1/2 + (1/2) cos(2 pi x'/d). Its transform has three spikes, 1/2 at m = 0 and 1/4 at
m = +-1, so the side dots have (1/4 / 1/2)^2 = 0.25 of the middle one (COS_I1, asserted with a numerical Fourier
series of t on 4000 points).

(b) A grating of bars, open and dark in equal widths: t = 1 where x'/d lies within 1/4 of a whole number, else 0.
Its dots at the order m have sinc^2(pi m/2) of the middle one (bars_I of _e3_11): (2/(m pi))^2 = 0.405, 0.045 and
0.016 at m = 1, 3, 5 (asserted, and asserted again by the numerical Fourier series of t), and none at the even
orders, marked by small open circles on the axis. The values are printed by the stems of m = 1, -3 and 5,
spread out so that they keep apart.
"""

import math

import numpy as np

from _e3_11 import COS_I1, W, bars_I
from phb.figlib import figure, style
from phb.figlib import physics as ph

MS = range(-5, 6)
BARS = {m: float(bars_I(m)) for m in MS}
assert [round(BARS[m], 3) for m in (1, 3, 5)] == [0.405, 0.045, 0.016]
assert all(abs(BARS[m] - (2 / (m * math.pi)) ** 2) < 1e-15 for m in (1, 3, 5))

_x = (np.arange(4000) + 0.5) / 4000


def _dots(t):
    c = np.array([np.mean(t * np.exp(2j * np.pi * m * _x)) for m in range(6)])
    return np.abs(c) ** 2 / abs(c[0]) ** 2


_cos = _dots(0.5 + 0.5 * np.cos(2 * np.pi * _x))
assert abs(_cos[1] - COS_I1) < 1e-12 and max(_cos[2:]) < 1e-20
_bar = _dots((np.abs(_x - np.round(_x)) < 0.25).astype(float))
assert all(abs(_bar[m] - BARS[m]) < 1e-5 for m in range(6))

ALT = ("Two rows. (a) At the left, the transmission of a grating over three periods, a smooth cosine between 0 "
       "and 1. At the right, its dots as stems against the order m from minus 5 to 5: a stem of height 1 at m = 0 "
       "and stems of 0.25 at m = plus and minus 1. (b) At the left, the transmission of a grating of bars, a square "
       "wave that is 1 for half of each period and 0 for the other half. At the right, stems at m = 0, plus and "
       "minus 1, 3 and 5, of heights 1, 0.405, 0.045 and 0.016; the even orders have no stem, only a small open "
       "circle on the axis.")


def bars_curve():
    xs, ys = [0.0], [1.0]
    for k in range(3):
        for x0, y in ((k + 0.25, 0.0), (k + 0.75, 1.0)):
            xs += [x0, x0]
            ys += [1.0 - y, y]
    xs.append(3.0)
    ys.append(1.0)
    return np.array(xs), np.array(ys)


def row(c, curve, dots, missing, labels):
    ft = ph.Frame(c, (0.0, 3.0), (0.0, 1.2), box=(0.0, 0.0, 3.2, 1.15))
    ft.axes(r"x'/d", "t", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False, over=0.15)
    ft.curve(curve, color="accent", width=style.CURVE)
    fm = ph.Frame(c, (-5.6, 5.6), (0.0, 1.2), box=(4.75, 0.0, 8.45, 1.15))
    fm.axes("m", r"I/I_0", xticks=list(MS), yticks=[0, 0.5, 1], grid=False, over=0.15)
    for m, v in dots.items():
        c.segment(fm(m, 0.0), fm(m, v), color="accent", width=style.CURVE)
        c.point(fm(m, v), color="accent", r=1.8)
    for m in missing:
        c.point(fm(m, 0.0), color="accent", hollow=True, r=1.8)
    for m, text, pos in labels:
        c.label(fm(m, dots[m]), text, pos=pos, gap=2.5)


@figure("e3-11-gratings", size=(W(1.0), 2.75), panels=2, cols=1, share=False, alt=ALT)
def gratings(a, b):
    xs = np.linspace(0.0, 3.0, 601)
    row(a, (xs, 0.5 + 0.5 * np.cos(2 * np.pi * xs)), {0: 1.0, 1: COS_I1, -1: COS_I1}, [], [(1, "0.25", "right")])
    a.caption = "a cosine grating"
    row(b, bars_curve(), {m: BARS[m] for m in MS if m % 2 == 1 or m == 0}, [-4, -2, 2, 4],
        [(1, "0.405", "right"), (-3, "0.045", "above"), (5, "0.016", "above")])
    b.caption = "a grating of bars"
