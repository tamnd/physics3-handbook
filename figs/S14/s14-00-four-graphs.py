"""S14, front matter, fig:s14-four-graphs. The four kinds of graph of S14.

Panels (a) to (c) show one motion of a car on a straight road: it starts from rest and speeds up at A1 for T1 seconds,
moves at a steady velocity for T2 seconds, and brakes at A3 to a stop. The program computes the velocity and the
position from the accelerations, so the three graphs agree: the slope of (a) is (b), the slope of (b) is (c), and the
shaded area under (b) is the last position in (a). Panel (d) is the force that stretches a spring against the stretch,
a straight line through the origin (Hooke's law), with K the stiffness of the spring. The text gives no numbers for
this figure, so the axes have no numbers.
"""

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

A1, T1, T2, A3 = 2.0, 5.0, 5.0, -2.5           # m/s^2, s, s, m/s^2
V1 = A1 * T1                                    # the steady velocity, m/s
T3 = -V1 / A3                                   # the time of braking, s
TA, TB, TEND = T1, T1 + T2, T1 + T2 + T3


def acc(t):
    return A1 if t < TA else 0.0 if t < TB else A3 if t < TEND else 0.0


def vel(t):
    if t < TA:
        return A1 * t
    if t < TB:
        return V1
    return max(V1 + A3 * (t - TB), 0.0)


def pos(t):
    if t < TA:
        return A1 * t ** 2 / 2
    x1 = A1 * TA ** 2 / 2
    if t < TB:
        return x1 + V1 * (t - TA)
    s = min(t, TEND) - TB
    return x1 + V1 * T2 + V1 * s + A3 * s ** 2 / 2


XEND = pos(TEND)
# the area under the velocity-time graph (trapezium rule on a fine grid) is the last position
_ts = np.linspace(0.0, TEND, 14001)
_vs = np.array([vel(t) for t in _ts])
assert abs(float(np.sum((_vs[1:] + _vs[:-1]) / 2 * np.diff(_ts))) - XEND) < 1e-3
assert abs(vel(TEND)) < 1e-12

TMAX = 16.0
K = 1.0                                         # the stiffness of the spring, in units of the drawing
ALT = ("Four small graphs in a row. The first three have time on the horizontal axis and show one motion. The "
       "position-time graph curves up, then is a straight sloping line, then curves over to a flat line. The "
       "velocity-time graph rises in a straight line, stays flat, then falls in a straight line to zero, with the "
       "area under it shaded. The acceleration-time graph is a positive step, then zero, then a negative step. The "
       "fourth graph has the stretch of a spring on the horizontal axis and the force on the vertical axis, and is a "
       "straight line through the origin.")


def frame(c, yr, y, title, x="t"):
    f = ph.Frame(c, (0.0, TMAX) if x == "t" else (0.0, 1.0), yr, box=(0.0, 0.0, 3.0, 2.4))
    f.axes(x, y, "", "", xticks=[], yticks=[], grid=False, over=0.25, xat=0.0 if yr[0] < 0 else None)
    c.text((1.5, -0.5), title)
    return f


@figure("s14-00-four-graphs", size=(FULL, 1.7), panels=4, aspect="auto", alt=ALT)
def four_graphs(a, b, c, d):
    fa = frame(a, (0.0, XEND * 1.1), "x", "position")
    fa.curve(pos, 0.0, TMAX, n=400)
    fb = frame(b, (0.0, V1 * 1.2), "v", "velocity")
    b.region(np.vstack([fb.fn(vel, 0.0, TEND, 400), [fb(TEND, 0.0), fb(0.0, 0.0)]]), color="accent")
    fb.curve(vel, 0.0, TMAX, n=400)
    fc = frame(c, (A3 * 1.3, A1 * 1.3), "a", "acceleration")
    for t0, t1 in ((0.0, TA), (TA, TB), (TB, TEND), (TEND, TMAX)):
        fc.curve(lambda t, t0=t0: acc(t0 + 1e-9), t0, t1, n=2)
    fd = frame(d, (0.0, 1.2), "F", "spring", x="x")
    fd.curve(lambda e: K * e, 0.0, 1.0, n=2)
