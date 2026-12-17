"""M1, Chapter 1, fig:lift-height-two-ways. A simulated lift ride: accelerometer with an offset against barometer.

The lift rests for 2 s, speeds up at 1.0 m/s^2 for 2 s to 2.0 m/s, moves at 2.0 m/s until 17 s and slows down at
1.0 m/s^2 until 19 s: it goes up 2 + 26 + 2 = 30 m in 17 s. The phone records a + 0.02 m/s^2; the trapezoid rule
integrates the record twice from rest, so the height drifts by 0.01 t^2 (6.25 m at 25 s). The barometer gives the true
height with a random error of 10 cm (seeded), one value each 0.5 s.
"""

import random

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style

OFF, DT, T1 = 0.02, 0.01, 25.0


def acc(t):
    if 2 <= t < 4:
        return 1.0
    if 17 <= t < 19:
        return -1.0
    return 0.0


def height(t):
    if t < 2:
        return 0.0
    if t < 4:
        return 0.5 * (t - 2) ** 2
    if t < 17:
        return 2 + 2 * (t - 4)
    if t < 19:
        return 28 + 2 * (t - 17) - 0.5 * (t - 17) ** 2
    return 30.0


assert height(T1) == 30.0
N = int(round(T1 / DT))
TS = [k * DT for k in range(N + 1)]
REC = [acc(t) + OFF for t in TS]
V, X = [0.0], [0.0]
for k in range(N):
    V.append(V[-1] + 0.5 * (REC[k] + REC[k + 1]) * DT)
    X.append(X[-1] + 0.5 * (V[k] + V[k + 1]) * DT)
assert abs(X[-1] - 30.0 - 0.01 * T1 ** 2) < 0.1
rng = random.Random(3)
BARO = [(0.5 * k, height(0.5 * k) + rng.gauss(0, 0.10)) for k in range(int(T1 / 0.5) + 1)]

ALT = ("Two graphs on one time axis from 0 to 25 seconds. Top: the recorded acceleration, plus 1 metre per second "
       "squared from 2 to 4 seconds, minus 1 from 17 to 19 seconds, and a little above zero elsewhere. Bottom: the "
       "height. A solid line rises from 0 to 30 metres between 2 and 19 seconds and stays flat. A dashed line "
       "follows it at first and ends about 6 metres higher. Points from the barometer lie on the solid line.")


@figure("m1-01-lift-height-two-ways", size=(WIDE, 3.4), alt=ALT)
def lift(c):
    fa = Frame(c, (0, 26), (-1.4, 1.4), (0, 6.0, 9.0, 8.6))
    fh = Frame(c, (0, 26), (0, 38), (0, 0, 9.0, 5.0))
    fa.axes(ylabel="a\\,(\\mathrm{m/s^2})", xticks=[5, 10, 15, 20, 25], xticklabels=[""] * 5, yticks=[-1, 1])
    c.curve([fa(t, a) for t, a in zip(TS[::5], REC[::5])], color="series1")
    fh.axes(ylabel="y\\,(\\mathrm{m})", xticks=[5, 10, 15, 20, 25], yticks=[10, 20, 30])
    c.curve(fh.fn(height, 0, T1, 500), color="ink", width=style.CURVE)
    c.curve([fh(t, x) for t, x in zip(TS[::10], X[::10])], color="series2", width=style.CURVE, dash="dashed")
    for t, y in BARO:
        c.point(fh(t, y), color="series1", r=1.2)
