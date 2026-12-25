"""R1, Chapter 1, fig:gal-double-star and eq:gal-double-star. If light kept the speed of its source (the rule of
Ritz), light sent at the time t by a star in a circular orbit of period P and speed beta c would arrive at
t + D/c - (D/c) beta cos(2 pi t / P), to first order in beta (exr:gal-double-fold). In units of P, with the constant
D/c taken away: y = x - lag cos(2 pi x), lag = (D/c) beta / P.

Three curves over two orbits, lag = 0.05, 0.16 and 0.40 (series1-3). The curve rises steadily while
lag < 1/(2 pi) = 0.159 and folds back beyond it (the derivative 1 + 2 pi lag sin(2 pi x) turns negative). A grey
line at the arrival time 0.75 meets the curve of lag 0.40 three times: one moment brings light from three parts of
the orbit.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LAGS = (0.05, 0.16, 0.40)
COLS = ("series1", "series2", "series3")
assert LAGS[0] < 1 / (2 * math.pi) < LAGS[2]
assert abs(LAGS[1] - 1 / (2 * math.pi)) < 0.002          # the middle curve is at the edge of folding


def arr(x: float, lag: float) -> float:
    return x - lag * math.cos(2 * math.pi * x)


Y3 = 0.75
xs = np.linspace(0, 2, 40001)
ys = np.array([arr(x, 0.40) for x in xs])
assert int(np.sum(np.diff(np.sign(ys - Y3)) != 0)) == 3   # three emission times over the two orbits give Y3
ys = np.array([arr(x, 0.05) for x in xs])
assert np.all(np.diff(ys) > 0)                            # the small lag gives a steady rise

ALT = ("A graph of the time of arrival against the time of emission, both in periods of the orbit, over two orbits. "
       "Three curves are drawn for time lags of 0.05, 0.16 and 0.40 period. The first is almost a straight line "
       "with small wiggles. The second has flat steps where it almost stops rising. The third folds back on itself "
       "twice in each orbit, so that a horizontal line at one arrival time crosses it three times.")


@figure("r1-01-double-star", size=(0.85 * 5.3, 2.7), alt=ALT)
def double_star(c):
    f = ph.Frame(c, (0, 2), (-0.5, 2.5), box=(0, 0, 3.0, 2.2))
    f.axes("", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 1, 2], xat=-0.5)
    c.segment(f(0, Y3), f(2, Y3), color="muted", width=style.CONSTR, dash="dashed")
    for lag, col in zip(LAGS, COLS):
        f.curve(lambda x, lag=lag: arr(x, lag), 0, 2, color=col, n=600)
    # the key at the top left, where the curves do not go
    c.text(f(0.05, 2.4), "time lag", pos="right", gap=1)
    for k, (lag, col) in enumerate(zip(LAGS, COLS)):
        y = 2.1 - 0.28 * k
        c.segment(f(0.08, y), f(0.28, y), color=col, width=style.CURVE)
        c.label(f(0.3, y), f"{lag:.2f}", pos="right", color=col, gap=2)
    c.text(f(2, -0.5) + (0.3, 0), "time sent (periods)", pos="right", gap=2)
    c.text(f(0, 2.5) + (-0.1, 0.35), "time of arrival (periods)", pos="right", gap=2)
