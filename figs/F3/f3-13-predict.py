"""F3, Chapter 13, fig:sod-predict. A body on a spring driven from rest, and the question of its later motion.

The oscillator of ex:sod-steady: omega0 = 20 1/s, gamma = 2 1/s, driven by F/m = 2 cos(16 t) m/s^2 from rest at
x = 0. Top: the drive F/m against t from 0 to 1.5 s (muted). Bottom: the position in mm, the exact solution
x = X cos(16 t - phi) + exp(-2 t)(A cos(omega_d t) + B sin(omega_d t)) with X = 12.692 mm, phi = 0.418224 rad,
A = -11.598 mm, B = -5.310 mm and omega_d = 19.8997 1/s, drawn for the first 0.5 s only (accent); a dotted line at
0.5 s and a question mark stand for the rest. x(0) = 0 and x'(0) = 0 are asserted.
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


def pos(t: float) -> float:
    return X * math.cos(W * t - PHI) + math.exp(-G * t) * (A * math.cos(WD * t) + B * math.sin(WD * t))


assert (round(X, 3), round(PHI, 6), round(A, 3), round(B, 3)) == (12.692, 0.418224, -11.598, -5.310)
assert abs(pos(0.0)) < 1e-12 and abs(pos(1e-6) - pos(-1e-6)) / 2e-6 < 1e-6

ALT = ("Two graphs against the time from 0 to 1.5 seconds. The upper one is the drive, a steady cosine between plus "
       "and minus 2. The lower one is the position of the body in millimetres: it starts at zero, at rest, and "
       "swings in an uneven way between about minus 11 and plus 14 millimetres for half a second. After half a "
       "second a dotted vertical line and a question mark stand in place of the rest of the motion.")


@figure("f3-13-predict", size=(WIDE, 2.4), alt=ALT)
def predict(c):
    top = ph.Frame(c, (0, 1.5), (-2.5, 2.5), box=(0, 1.5, 3.0, 2.15))
    top.axes("t", "F/m", "s", "m/s^2", xticks=[0, 0.5, 1.0, 1.5], xticklabels=["", "", "", ""], yticks=[-2, 0, 2],
             grid=False)
    c.segment(top(0, 0), top(1.5, 0), color="muted", width=style.CONSTR)
    top.curve(lambda t: FM * math.cos(W * t), 0, 1.5, color="muted", n=500)
    f = ph.Frame(c, (0, 1.5), (-18, 18), box=(0, 0, 3.0, 1.2))
    f.axes("t", "x", "s", "mm", xticks=[0, 0.5, 1.0, 1.5], yticks=[-10, 0, 10], grid=False)
    c.segment(f(0, 0), f(1.5, 0), color="muted", width=style.CONSTR)
    f.curve(pos, 0, 0.5, color="accent", n=300)
    c.segment(f(0.5, -17), f(0.5, 17), color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(1.0, 6), "?", pos="center")
