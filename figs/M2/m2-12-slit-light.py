"""M2, Chapter 12, fig:itf-slit-light. The road to Volume E3: red light of 633 nm passes a slit a = 0.10 mm wide and
falls on a screen L = 2.0 m away (far: a^2/lambda = 1.6 cm << L). The same formula as for sound and water,
I/I_0 = [sin(Phi/2)/(Phi/2)]^2 with Phi = k a sin(theta), and y = L tan(theta) on the screen. The first dark places
are at sin(theta) = lambda/a = 0.00633, theta = 0.363 deg, y = 12.7 mm. (a) The screen as the eye sees it: the shade
follows (I/I_0)^0.4, a compressed scale, so that the weak side bands (0.047 of the middle and less) show. (b) The
intensity along the screen."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_12e import gap_rel

ALT = ("Two parts that share one horizontal axis, the position on a screen from minus 40 to 40 millimetres. Top: a "
       "strip of the screen with a wide bright red band in the middle and weaker, narrower bands on each side, "
       "separated by dark places. Bottom: a graph of intensity divided by its middle value against the position. It "
       "has a tall peak in the middle with zeros at minus and plus 12.7 millimetres, and small side peaks beyond.")

LAMBDA, A, L = 633e-9, 0.10e-3, 2.0
Y1 = L * math.tan(math.asin(LAMBDA / A)) * 1e3
assert abs(Y1 - 12.66) < 0.01


def rel(ymm):
    th = np.arctan(np.asarray(ymm, float) * 1e-3 / L)
    return gap_rel(th, A, LAMBDA)


@figure("m2-12-slit-light", size=(FULL, 2.4), aspect="auto", alt=ALT)
def slit(c):
    lo, hi = -40.0, 40.0
    f = ph.Frame(c, (lo, hi), (0, 1), box=(0, 0, 6.0, 2.0))
    ys = np.linspace(lo, hi, 321)
    w = (hi - lo) / 320
    for y in ys:
        v = float(rel(y)) ** 0.4
        p0, p1 = f(y - w / 2, 0), f(y + w / 2, 0)
        c.path([(p0[0], 2.6), (p1[0] + 0.005, 2.6), (p1[0] + 0.005, 3.1), (p0[0], 3.1)], color=None,
               closed=True, fill=tint("accent", 1 - 0.9 * v), layer=1)
    c.path([(0, 2.6), (6.0, 2.6), (6.0, 3.1), (0, 3.1)], color="ink", width=style.AXIS, closed=True)
    c.text((6.0, 2.85), "screen", pos="right", gap=4)
    f.axes("y", "I/I_0", "mm", "", xticks=[-40, -20, 0, 20, 40], yticks=[0, 0.5, 1], grid=True)
    f.curve(lambda y: float(rel(y)), lo, hi, n=800)
    for s in (1, -1):
        f.point(s * Y1, 0, color="ink", r=2.0)
    c.label(f(Y1, 0), "12.7", pos="above", gap=10)
