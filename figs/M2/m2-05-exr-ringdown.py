"""M2, Chapter 5, fig:chn-exr-ringdown (exr:chn-ringdown). A made-up track for the exercise: bead 1 in the free swing
of mode 2 of four beads of 15 g, 15 cm apart, on a cord with F_T = 3.0 N, as Tracker gives it at 240 frames per
second. omega_0 = sqrt(F_T/(m a)) = 36.5 rad/s and f_2 = 2 omega_0 sin(pi/5)/(2 pi) = 6.83 Hz, so 10 swings take
1.464 s. y = 8 mm exp(-(t - t1)/tau) cos(2 pi f_2 (t - t1)), with Q = 100, tau = Q/(pi f_2) = 4.7 s, and the first
marked maximum at t1 = 0.200 s, the second at t1 + 1.464 s = 1.664 s. The solution reads them as 0.20 s and 1.66 s.
The grid is every 0.1 s."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the displacement y 1 of bead 1 in millimetres, from minus 10 to 10, against the time in seconds, "
       "from 0 to 2.0, with a grid line every 0.1 seconds. A row of close dots forms a sine wave with about 14 "
       "swings, whose height shrinks slowly from 8 to about 5.5 millimetres. Two dashed vertical lines mark two "
       "maxima, at 0.20 and 1.66 seconds, ten swings apart.")

F2 = 10 / 1.464
TAU = 100 / (math.pi * F2)
T1 = 0.200


def y(t):
    return 8.0 * np.exp(-(t - T1) / TAU) * np.cos(2 * math.pi * F2 * (t - T1))


@figure("m2-05-exr-ringdown", size=(FULL, 2.3), alt=ALT)
def exr_ringdown(c):
    f = ph.Frame(c, (0, 2.0), (-10, 10), box=(0, 0, 4.6, 1.9))
    xt = [round(0.1 * i, 1) for i in range(21)]
    f.axes("t", "y_1", "s", "mm", xticks=xt, xticklabels=[f"{t:.1f}" if i % 5 == 0 else "" for i, t in enumerate(xt)],
           yticks=[-8, -4, 0, 4, 8], grid=True)
    ts = np.arange(0, 2.0, 1 / 240)
    f.curve((ts, y(ts)), color="muted", width=style.CONSTR)
    for t in ts:
        f.point(t, y(t), r=0.55)
    for t in (T1, T1 + 1.464):
        c.path([f(t, -10), f(t, 10)], color="accent", width=style.CTRL, dash="dashed")
