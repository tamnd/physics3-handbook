"""E1, Chapter 6, fig:cur-drude-velocity. The velocity of one electron along the field, in the Drude model.

Between collisions the force -eE gives the electron the acceleration -eE/m, so v_x falls along straight lines of one
slope. At each collision v_x jumps to a new random value with mean zero (the electron forgets its past). The times
between collisions are random with the mean tau. The mean of v_x over a long time is v_d = -eE tau/m, the dashed line.
The numbers are in units: tau = 1 and eE tau / m = 1. Model and seed: exponential free times, a jump to a normal
random value of spread 2.5.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

rng = np.random.default_rng(4)
N = 18
FREE = rng.exponential(1.0, N)
START = rng.normal(0.0, 2.5, N)
T0 = np.concatenate([[0], np.cumsum(FREE)])
# a long run with the same law gives the mean -1 (the drift)
rl = np.random.default_rng(1)
ft = rl.exponential(1.0, 200000)
v0 = rl.normal(0.0, 2.5, 200000)
MEAN = float(np.sum(v0 * ft - 0.5 * ft ** 2) / np.sum(ft))
assert abs(MEAN + 1.0) < 0.05, MEAN
TMAX = 12.0

ALT = ("A graph of the velocity v_x of one electron against time. The curve is a saw: it falls along straight lines "
       "of one slope, minus e E over m, and at each collision jumps to a new random value, up or down. The times "
       "between jumps are random, with a mean tau. A dashed horizontal line below zero marks the mean of v_x, the "
       "drift velocity, minus e E tau over m.")


@figure("e1-06-drude-velocity", size=(FULL, 1.9), alt=ALT)
def vel(c):
    f = ph.Frame(c, (0, TMAX), (-7, 5), box=(0, 0, 9, 2.6))
    f.axes("t/\\tau", "v_x", yunit="", xticks=range(0, 13, 2), yticks=[-4, 0, 4],
           yticklabels=[r"-4", "0", "4"], xat=-7)
    for k in range(N):
        t0, t1 = T0[k], min(T0[k + 1], TMAX)
        if t0 >= TMAX:
            break
        v1 = START[k] - (t1 - t0)
        c.path([f(t0, START[k]), f(t1, v1)], color="ink", width=style.VECTOR)
        if T0[k + 1] < TMAX:
            c.path([f(t1, v1), f(t1, START[k + 1])], color="muted", width=style.CTRL, dash="dotted")
            c.point(f(t1, v1), r=1.2, color="muted")
    c.path([f(0, -1), f(TMAX, -1)], color="accent", width=style.VECTOR, dash="dashed")
    c.label(f(TMAX, -1), r"v_\mathrm{d} = -eE\tau/m", pos="right", color="accent")
    c.path([f(0, 0), f(TMAX, 0)], color="muted", width=style.CTRL)
    c.label(f(0.2, 4.6), r"\text{units: } eE\tau/m = 1", pos="right", size="footnotesize")
