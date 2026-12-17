"""M1, Chapter 1, fig:changing-acceleration. A phone on a shaking table: a = a0 cos(wt), from rest at x = 0.

a0 = 2.0 m/s^2, w = 2 pi rad/s. v = (a0/w) sin(wt), amplitude 0.318 m/s; x = (a0/w^2)(1 - cos wt), from 0 to 2 a0/w^2 =
10.1 cm. The dashed curve is x with v(0) = 0.05 m/s by mistake: it gains 5 cm each second (15 cm at 3 s).
"""

import math

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style

A0, W = 2.0, 2 * math.pi
VA, XA = A0 / W, A0 / W ** 2
assert abs(VA - 0.318) < 1e-3 and abs(200 * XA - 10.1) < 0.05
V0 = 0.05


def x_cm(t, v0=0.0):
    return 100 * (XA * (1 - math.cos(W * t)) + v0 * t)


ALT = ("Three graphs on one time axis from 0 to 3 seconds. Bottom: the acceleration, a cosine between plus and minus "
       "2 metres per second squared. Middle: the velocity, a sine between plus and minus 0.32 metres per second. "
       "Top: the position in centimetres, which swings between 0 and 10.1; a dashed curve that starts with a small "
       "velocity rises away from it to about 25 centimetres.")


@figure("m1-01-changing-acceleration", size=(WIDE, 3.6), alt=ALT)
def changing(c):
    fx = Frame(c, (0, 3.15), (0, 27), (0, 6.4, 9.0, 9.4))
    fv = Frame(c, (0, 3.15), (-0.42, 0.42), (0, 3.2, 9.0, 5.4))
    fa = Frame(c, (0, 3.15), (-2.6, 2.6), (0, 0, 9.0, 2.2))
    fx.axes(ylabel="x\\,(\\mathrm{cm})", xticks=[1, 2, 3], yticks=[10.1, 20], yticklabels=["10.1", "20"],
            xticklabels=["", "", ""])
    c.curve(fx.fn(x_cm, 0, 3, 300), color="accent")
    c.curve(fx.fn(lambda t: x_cm(t, V0), 0, 3, 300), color="muted", width=style.VECTOR, dash="dashed")
    fv.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[1, 2, 3], yticks=[-0.32, 0.32], yticklabels=["-0.32", "0.32"],
            xticklabels=["", "", ""], xat=0.0)
    c.curve(fv.fn(lambda t: VA * math.sin(W * t), 0, 3, 300), color="accent")
    fa.axes(ylabel="a\\,(\\mathrm{m/s^2})", xticks=[1, 2, 3], yticks=[-2, 2])
    c.curve(fa.fn(lambda t: A0 * math.cos(W * t), 0, 3, 300), color="accent")
