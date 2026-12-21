"""F3, Chapter 2, fig:ser-swing-apart. Two pendulums, released at 10 and 90 degrees, swing apart.

theta'' = -(g/L) sin(theta), with g/L = (2 pi)^2 so that T0 = 1, integrated by RK4 with the step 1e-3 T0 from rest at
theta0, for 0 <= t <= 5 T0. The periods from the zero crossings of the integration are 1.001907 T0 and 1.180341 T0,
the same as 1/AGM(1, cos(theta0/2)) (asserted). theta/theta0 is drawn for both: 10 degrees solid grey, 90 degrees
solid ink, and the small-angle motion cos(2 pi t/T0) dashed, which lies on the 10 degree curve. At t = 3.3 T0 (accent
line) the 90 degree pendulum has made 2.80 of its own periods and the 10 degree one 3.29, half a period more
(asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W2 = (2 * math.pi) ** 2
H = 1e-3
TEND = 5.0
TMARK = 3.3


def agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def swing(deg):
    """RK4 for (theta, omega) from rest at deg degrees: the times and the angles."""
    def acc(th):
        return -W2 * math.sin(th)

    n = round(TEND / H)
    th, om = math.radians(deg), 0.0
    out = np.empty(n + 1)
    out[0] = th
    for i in range(n):
        k1t, k1o = om, acc(th)
        k2t, k2o = om + H / 2 * k1o, acc(th + H / 2 * k1t)
        k3t, k3o = om + H / 2 * k2o, acc(th + H / 2 * k2t)
        k4t, k4o = om + H * k3o, acc(th + H * k3t)
        th += H / 6 * (k1t + 2 * k2t + 2 * k3t + k4t)
        om += H / 6 * (k1o + 2 * k2o + 2 * k3o + k4o)
        out[i + 1] = th
    return np.linspace(0, TEND, n + 1), out


def period(t, th):
    """Four times the first zero crossing, by linear interpolation."""
    i = int(np.argmax(th < 0))
    t0 = t[i - 1] + (t[i] - t[i - 1]) * th[i - 1] / (th[i - 1] - th[i])
    return 4 * t0


T, TH10 = swing(10.0)
_, TH90 = swing(90.0)
P10, P90 = period(T, TH10), period(T, TH90)
assert abs(P10 - 1 / agm(1, math.cos(math.radians(5)))) < 1e-6 and round(P10, 6) == 1.001907
assert abs(P90 - 1 / agm(1, math.cos(math.radians(45)))) < 1e-6 and round(P90, 6) == 1.180341
N10, N90 = TMARK / P10, TMARK / P90
assert round(N90, 1) == 2.8 and abs((N10 - N90) - 0.5) < 0.01
Y10, Y90 = TH10 / math.radians(10), TH90 / math.radians(90)
K = round(TMARK / H)

ALT = ("A graph of the angle divided by the amplitude against the time t over T 0 from 0 to 5, for two pendulums "
       "released at 10 and 90 degrees. Both start at 1. The pendulum at 10 degrees, a grey curve, swings almost "
       "exactly as the dashed small-angle cosine, which lies on it. The pendulum at 90 degrees, a black curve, has a "
       "longer period and falls more behind at each swing. A vertical line at t = 3.3 T 0 marks the moment when the "
       "two are half a period apart: one is near its lowest point going one way while the other goes the opposite "
       "way.")


@figure("f3-02-swing-apart", size=(FULL, 2.4), alt=ALT)
def swing_apart(c):
    f = ph.Frame(c, (0, TEND), (-1.1, 1.1), box=(0, 0, 4.6, 2.0))
    f.axes("t/T_0", "\\theta/\\theta_0", xticks=[0, 1, 2, 3, 4, 5], yticks=[-1, 0, 1], xat=-1.1)
    c.segment(f(0, 0), f(TEND, 0), color="light", width=style.GRID)
    c.segment(f(TMARK, -1.1), f(TMARK, 1.1), color="accent", width=style.VECTOR)
    c.label(f(TMARK, 1.1), "t = 3.3\\,T_0", pos="above", color="accent", gap=3)
    f.curve((T, Y10), color="muted", width=2.0)
    f.curve(lambda t: math.cos(2 * math.pi * t), 0, TEND, color="ink", width=style.VECTOR, dash="dashed", n=500)
    f.curve((T, Y90), color="ink", width=style.CURVE)
    f.point(TMARK, Y10[K], color="accent", r=2.2)
    f.point(TMARK, Y90[K], color="accent", r=2.2)
    c.label(f(TEND, Y10[-1]), "\\theta_0 = 10^\\circ", pos="above right", gap=2)
    c.label(f(TEND, Y10[-1]), "\\cos(2\\pi t/T_0)", pos="below right", gap=2)
    c.label(f(TEND, Y90[-1]), "\\theta_0 = 90^\\circ", pos="right", gap=3)
