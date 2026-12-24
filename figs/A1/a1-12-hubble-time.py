"""A1, Chapter 12, fig:bbg-hubble-time. The scale factor of the Planck model near today, and the straight line that
keeps today's rate of growth, against the time from today.

The model is that of figs/A1/_a1_12b.py (planck2020): H0 = 67.4 km/s/Mpc, Omega_m = 0.315, Omega_r = 9.1e-5,
Omega_Lambda = 0.685, with t(a) = (1/H0) integral da / (a E(a)).
- The line: a = 1 + H0 (t - t0), the tangent of the curve today, since da/dt = H0 at a = 1. It meets a = 0 at
  t - t0 = -1/H0 = -14.51 Gyr, the Hubble time (eq:bbg-hubble-time).
- The curve meets a = 0 at t - t0 = -13.79 Gyr, the age of the model, 0.72 Gyr after the line. Going back from
  today the curve falls more slowly than the line, since da/dt < H0 from a = 0.343 (3.4 Gyr after the start) to
  today, and lies above it; earlier it falls steeply, crosses the line at
  -13.46 Gyr (a = 0.072) and reaches 0.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import H0_GYR, PLANCK, T_HUBBLE, age, e2a4, time

T0 = age(PLANCK)
X0, X1, Y0, Y1 = -16.0, 4.0, 0.0, 1.3
AA = np.geomspace(1e-4, 1.32, 900)
TT = np.array([time(a, PLANCK) for a in AA]) - T0
KEEP = TT <= X1

assert abs(T_HUBBLE - 14.51) < 0.005 and abs(T0 - 13.79) < 0.005
assert abs(np.interp(0.0, TT, AA) - 1) < 1e-4
k = int(np.argmin(abs(AA - 1)))
assert abs((AA[k + 1] - AA[k - 1]) / (TT[k + 1] - TT[k - 1]) - H0_GYR) < 2e-4        # da/dt = H0 today
MID = (TT > -13.0) & (TT < -0.5)
assert np.all(AA[MID] > 1 + TT[MID] / T_HUBBLE)                        # the curve above the line, back to -13 Gyr
assert np.all(AA[TT < -13.6] < 1 + TT[TT < -13.6] / T_HUBBLE)           # and below it near the start
assert abs(e2a4(0.343, PLANCK) ** 0.5 / 0.343 - 1) < 0.002 and abs(time(0.343, PLANCK) - 3.41) < 0.01

ALT = ("A graph of the scale factor a, from 0 to 1.3, against the time from today, from 16 billion years ago to 4 "
       "billion years ahead. The curve of the Planck model passes through a = 1 today, marked with a dot. A "
       "straight dashed line touches the curve there: the growth at today's rate. Going back in time, the line "
       "reaches a = 0 14.5 billion years ago, the Hubble time 1/H0. The curve stays above the line for most of the "
       "way back, then drops steeply and reaches a = 0 later, 13.8 billion years ago, the age of the universe.")


@figure("a1-12-hubble-time", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def hubble_time(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 4.0, 2.4))
    f.axes("t - t_0", "a", "Gyr", "", xticks=[-15, -10, -5, 0], yticks=[0, 0.5, 1], over=(0.2, 0.15))
    c.path([f(-T_HUBBLE, 0), f(X1, 1 + X1 / T_HUBBLE)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((TT[KEEP], AA[KEEP]), color="accent", width=style.CURVE)
    c.path([f(0, 0), f(0, 1)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(0, 1), color="accent", r=2.0)
    c.text(f(0, 1), "today", pos="below right", gap=3, color="accent")
    c.text(f(-8.0, 1 - 8.0 / T_HUBBLE), "today's rate", pos="below right", gap=3)
    c.text(f(-7.0, np.interp(-7.0, TT, AA)), "Planck model", pos="above left", gap=3, color="accent")
    c.point(f(-T_HUBBLE, 0), color="ink", r=2.0)
    c.point(f(-T0, 0), color="accent", r=2.0)
    c.path([f(-T_HUBBLE, 0), f(-T_HUBBLE, 1.12)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(-T_HUBBLE, 1.12), r"Hubble time, $1/H_0$ = 14.5 Gyr", pos="right", gap=2)
    c.path([f(-T0, 0), f(-T0, 0.8)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(-T0, 0.8), "age, 13.8 Gyr", pos="right", gap=2, color="accent")
