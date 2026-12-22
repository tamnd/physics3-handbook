"""F4, Chapter 2, fig:ctr-mean-value. The steady temperature of the disc of ex:ctr-disc-centre.

The disc has the radius 10 cm; its edge is held at 80 degC on the arc from 0 to 90 degrees (accent) and at 20 degC
elsewhere. The steady temperature is T = 20 + 60 h, with h the harmonic function of the unit disc that is 1 on the
arc and 0 on the rest of the edge, h(z) = (1/pi) arg((e^{i pi/2} - z)/(1 - z)) - 1/4 with the angle taken in
[0, 2 pi), checked against the Poisson integral at 0.3 + 0.4i (asserted). (a) The isotherms T = 25, 30, 35, 40, 50
and 60 degC (ph.contour, in cm), the 35 degC one through the centre (asserted T(0) = 35), and the dashed circle of
radius 5 cm. (b) T against the angle on the edge (accent, a step from 80 to 20 degC) and on the circle of radius 5 cm
(ink, from 25.24 to 54.12 degC), and their common mean 35 degC (dashed); the mean on the circle of 5 cm is a sum
over 3600 equal steps (asserted to 1e-9).
"""

import math

import numpy as np
from _f4_01 import xy
from _f4_02 import circle_pts, runs

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RAD = 10.0
LEVELS = [25, 30, 35, 40, 50, 60]


def h(z):
    return np.mod(np.angle((1j - z) / (1 - z)), 2 * math.pi) / math.pi - 0.25


def temp(x, y):
    z = complex(x, y) / RAD
    if abs(z) > 0.998:
        z *= 0.998 / abs(z)
    return 20 + 60 * float(h(z))


def poisson(z, n=20000):
    t = (np.arange(n) + 0.5) * 2 * math.pi / n
    edge = np.where(t < math.pi / 2, 1.0, 0.0)
    return float(np.mean(edge * (1 - abs(z) ** 2) / np.abs(np.exp(1j * t) - z) ** 2))


assert abs(float(h(0.3 + 0.4j)) - poisson(0.3 + 0.4j)) < 1e-6
assert abs(temp(0.0, 0.0) - 35) < 1e-12
ANG = np.linspace(0, 360, 3601)
T5 = 20 + 60 * h(0.5 * np.exp(1j * np.radians(ANG)))
assert abs(T5[:-1].mean() - 35) < 1e-9
assert round(float(T5.min()), 2) == 25.24 and round(float(T5.max()), 2) == 54.12
EDGE = np.where(ANG < 90, 80.0, 20.0)

ALT = ("(a) A disc seen from above, with a coloured arc on its edge from the right round to the top. Curved isotherms "
       "fan out from the two ends of the arc and bow toward the centre; the hotter ones hug the arc and the cooler "
       "ones reach to the far side. One isotherm passes through the centre. A dashed circle of half the radius is "
       "drawn round the centre. (b) A graph of the temperature against the angle from 0 to 360 degrees. The edge "
       "value, in colour, is a step: 80 from 0 to 90 degrees and 20 after. On the dashed circle the temperature is "
       "a smooth hump between about 25 and 54. A dashed horizontal line at 35 marks the mean of both.")


@figure("f4-02-mean-value", size=(FULL, 2.2), panels=2, ratios=(0.85, 1.15), share=False, alt=ALT)
def mean_value(a, b):
    a.view(-11.5, 11.5, -11.5, 11.5)
    a.circle((0.0, 0.0), RAD, color="ink", width=style.VECTOR)
    a.path(xy(circle_pts(0, RAD, 0, math.pi / 2, 91)), color="accent", width=2.2)
    box = (-RAD, RAD, -RAD, RAD)
    for lev in LEVELS:
        for pts in ph.contour(temp, box, lev, n=240):
            for q in runs(pts, np.hypot(pts[:, 0], pts[:, 1]) < RAD):
                a.path(q, color="ink", width=style.VECTOR)
    a.circle((0.0, 0.0), 5.0, color="ink", width=style.CTRL, dash="dashed")
    a.point((0.0, 0.0), r=1.8)
    a.caption = "isotherms"

    f = ph.Frame(b, (0, 360), (0, 90), box=(0, 0, 2.8, 1.9))
    f.axes("\\theta", "T", "°", "°C", xticks=[0, 90, 180, 270, 360], yticks=[0, 20, 35, 50, 80], grid=False)
    f.curve((ANG, EDGE), color="accent", width=style.CURVE)
    f.curve((ANG, T5), color="ink", width=style.CURVE)
    f.curve((np.array([0, 360]), np.array([35, 35])), color="muted", width=style.CTRL, dash="dashed")
    b.caption = "temperature round the circle"
