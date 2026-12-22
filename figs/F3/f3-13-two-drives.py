"""F3, Chapter 13, fig:sod-two-drives. Two drives at once: the responses add.

An oscillator with omega0 = 1 1/s, m = 1 kg, k = 1 N/m and Q = 10 (gamma = 0.05 1/s), from t = 0 to 20 s. (a) The
force 0.2 cos t + 1.0 cos 3t in N (accent) and its two parts (muted). (b) The steady state in m: the response
2.0 cos(t - pi/2) to the first part and 0.12491 cos(3t - phi2) with phi2 = pi - 0.03748 rad to the second (muted),
and their sum (accent). Each response is the complex amplitude of eq:sod-complex-amplitude (asserted).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 0.05
PARTS = [(0.2, 1.0), (1.0, 3.0)]


def response(f0: float, w: float) -> tuple[float, float]:
    z = f0 / complex(1 - w * w, 2 * G * w)
    return abs(z), -math.atan2(z.imag, z.real)


(X1, P1), (X2, P2) = (response(*p) for p in PARTS)
assert (round(X1, 4), round(P1, 6)) == (2.0, round(math.pi / 2, 6))
assert (round(X2, 5), round(math.pi - P2, 5)) == (0.12491, 0.03748)


def force(t: float) -> float:
    return sum(f0 * math.cos(w * t) for f0, w in PARTS)


def x1(t: float) -> float:
    return X1 * math.cos(t - P1)


def x2(t: float) -> float:
    return X2 * math.cos(3 * t - P2)


_t = 2.0
_d = 1e-4
_x = lambda t: x1(t) + x2(t)  # noqa: E731
_acc = (_x(_t + _d) - 2 * _x(_t) + _x(_t - _d)) / _d ** 2
_vel = (_x(_t + _d) - _x(_t - _d)) / (2 * _d)
assert abs(_acc + 2 * G * _vel + _x(_t) - force(_t)) < 1e-5

ALT = ("(a) The force in newtons against the time from 0 to 20 seconds: a fast wave of amplitude 1 riding on a slow "
       "wave of amplitude 0.2, with the two parts drawn in grey. (b) The position in metres against the same time: "
       "a slow wave of amplitude 2 with a small fast ripple of about 0.12 on it. The two parts are drawn in grey: "
       "the large slow one and the small fast one.")


@figure("f3-13-two-drives", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def two_drives(a, b):
    f = ph.Frame(a, (0, 20), (-1.3, 1.3), box=(0, 0, 2.3, 1.5))
    f.axes("t", "F", "s", "N", xticks=[0, 5, 10, 15, 20], yticks=[-1, 0, 1], grid=False)
    a.segment(f(0, 0), f(20, 0), color="muted", width=style.CONSTR)
    f.curve(lambda t: 0.2 * math.cos(t), 0, 20, color="muted", width=style.CTRL, n=400)
    f.curve(lambda t: math.cos(3 * t), 0, 20, color="muted", width=style.CTRL, n=800)
    f.curve(force, 0, 20, color="accent", n=1000)
    a.caption = "force"

    g = ph.Frame(b, (0, 20), (-2.3, 2.3), box=(0, 0, 2.3, 1.5))
    g.axes("t", "x", "s", "m", xticks=[0, 5, 10, 15, 20], yticks=[-2, -1, 0, 1, 2], grid=False)
    b.segment(g(0, 0), g(20, 0), color="muted", width=style.CONSTR)
    g.curve(x1, 0, 20, color="muted", width=style.CTRL, n=400)
    g.curve(x2, 0, 20, color="muted", width=style.CTRL, n=800)
    g.curve(lambda t: x1(t) + x2(t), 0, 20, color="accent", n=1000)
    b.caption = "response"
