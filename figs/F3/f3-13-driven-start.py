"""F3, Chapter 13, fig:sod-driven-start. A driven oscillator from rest: the transient dies and the steady state stays.

The oscillator of ex:sod-steady: omega0 = 20 1/s, gamma = 2 1/s, F0/m = 2 m/s^2, drive frequency 16 1/s, from
rest at x = 0. The full motion x = X cos(16 t - phi) + exp(-2 t)(A cos(omega_d t) + B sin(omega_d t)) in mm
(solid, accent) and the steady state X cos(16 t - phi) with X = 12.692 mm (dashed, muted), from 0 to 3 s.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

W0, G, W, FM = 20.0, 2.0, 16.0, 2.0
_z = FM / complex(W0 ** 2 - W ** 2, 2 * G * W)
X, PHI = abs(_z) * 1e3, -math.atan2(_z.imag, _z.real)
WD = math.sqrt(W0 ** 2 - G ** 2)
A = -X * math.cos(PHI)
B = (G * A - W * X * math.sin(PHI)) / WD


def steady(t: float) -> float:
    return X * math.cos(W * t - PHI)


def full(t: float) -> float:
    return steady(t) + math.exp(-G * t) * (A * math.cos(WD * t) + B * math.sin(WD * t))


assert (round(X, 2), round(WD, 2)) == (12.69, 19.90)
assert abs(full(0.0)) < 1e-12 and abs(full(1e-6) - full(-1e-6)) / 2e-6 < 1e-6
assert max(abs(full(k / 1000) - steady(k / 1000)) for k in range(3000, 3101)) < 0.04
_big = max(abs(full(k / 2000)) for k in range(2001))
assert 15 < _big < 16, _big

ALT = ("A graph of the position in millimetres against the time from 0 to 3 seconds. A dashed curve is a steady "
       "cosine of amplitude about 13 millimetres. A solid curve starts at zero, swings unevenly at first, up to "
       "about 15 millimetres, and by about 2 seconds lies on the dashed curve, which it then follows.")


@figure("f3-13-driven-start", size=(WIDE, 2.0), alt=ALT)
def driven_start(c):
    f = ph.Frame(c, (0, 3), (-18, 18), box=(0, 0, 3.2, 1.55))
    f.axes("t", "x", "s", "mm", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[-15, -10, -5, 0, 5, 10, 15], grid=False)
    c.segment(f(0, 0), f(3, 0), color="muted", width=style.CONSTR)
    f.curve(steady, 0, 3, color="muted", dash="dashed", n=900)
    f.curve(full, 0, 3, color="accent", n=1500)
