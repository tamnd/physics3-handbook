"""B1, Chapter 2, fig:jmp-power-time. The power of the ground reaction force, P = F_N v, for the model force plate
record of the opening figure (70 kg; the force joined by cosine pieces between the points of KNOTS; the velocity v
of the centre of mass by the trapezoid rule in steps of 0.1 ms), from the start of the dip to take-off. While the
body moves down (v < 0) the power is negative: the legs brake the fall and take energy out. From the bottom of the
dip to take-off it is positive; its peak comes shortly before take-off. The dashed line is the mean power over the
push, the work of F_N from the bottom to take-off divided by the push time. The asserts check the numbers of
Section 2."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, DT = 9.81, 70.0, 1e-4
KNOTS = [(0.0, 1.0), (0.40, 1.0), (0.58, 0.30), (0.74, 1.0), (0.84, 2.6), (1.05, 2.4), (1.10, 0.0)]


def joined(knots, t):
    """The force of the knots at the time t: a cosine piece between each pair, so the slope is zero at each knot."""
    for (t0, f0), (t1, f1) in zip(knots, knots[1:]):
        if t0 <= t <= t1:
            s = (t - t0) / (t1 - t0)
            return f0 + (f1 - f0) * (1 - math.cos(math.pi * s)) / 2
    raise ValueError(t)


TS = np.arange(0, KNOTS[-1][0] + DT / 2, DT)
FS = np.array([joined(KNOTS, t) for t in TS])
A = G * (FS - 1)
V = np.concatenate([[0.0], np.cumsum((A[1:] + A[:-1]) / 2 * DT)])
Y = np.concatenate([[0.0], np.cumsum((V[1:] + V[:-1]) / 2 * DT)])
P = M * G * FS * V                                   # watts
I0 = int(np.argmin(Y))                               # the bottom of the dip, where v = 0
T_BOT, T_OFF = TS[I0], TS[-1]
T_P = T_OFF - T_BOT
WORK = float(np.trapezoid(P[I0:], TS[I0:]))
P_MEAN = WORK / T_P
IP, IM = int(np.argmax(P)), int(np.argmin(P))
P_PEAK, T_PEAK, P_MIN, T_MIN = P[IP], TS[IP], P[IM], TS[IM]
assert abs(T_BOT - 0.8645) < 2e-4 and abs(T_P - 0.2355) < 2e-4
assert abs(WORK - 551.1) < 0.1 and abs(P_MEAN - 2340) < 1
assert abs(P_PEAK - 4491) < 1 and abs(T_OFF - T_PEAK - 0.0475) < 2e-4
assert abs(P_MIN + 1314) < 1 and abs(T_MIN - 0.801) < 1e-3
assert abs(0.5 * M * V[-1] ** 2 + M * G * (Y[-1] - Y[I0]) - WORK) < 0.1   # the work of the push: KE + mg d

ALT = ("A graph of the power in kilowatts, from minus 2 to 5, against the time in seconds, from 0.4 to 1.1. The "
       "curve starts at zero, falls below zero, levels off near 0.74 seconds, then falls to a minimum of minus "
       "1.31 kilowatts near 0.80 seconds. It crosses zero at the bottom of the dip, at 0.865 seconds, rises to a "
       "peak of 4.49 kilowatts near 1.05 seconds and falls fast to zero at take-off at 1.1 seconds. A dashed "
       "horizontal line at 2.34 kilowatts runs from the bottom of the dip to take-off and is labelled mean.")


@figure("b1-02-power-time", size=(4.7, 2.3), aspect="auto", alt=ALT)
def power_time(c):
    ph.plot_frame(c, 0.4, 1.15, -2, 5, x="t", xunit="s", y="P", yunit="kW", xticks=[0.4, 0.6, 0.8, 1.0],
                  yticks=[-2, -1, 0, 1, 2, 3, 4, 5])
    sel = slice(int(round(0.4 / DT)), None, 10)
    c.segment((0.4, 0), (1.15, 0), color="muted", width=0.5)
    c.curve(list(zip(TS[sel], P[sel] / 1000)), color="accent")
    c.segment((T_BOT, P_MEAN / 1000), (T_OFF, P_MEAN / 1000), color="muted", width=0.8, dash="dashed")
    c.text((T_BOT, P_MEAN / 1000), "mean", pos="left")
    c.label((T_BOT, P_MEAN / 1000), rf"{P_MEAN / 1000:.2f}\ \mathrm{{kW}}", pos="above left")
    ph.particle(c, (T_PEAK, P_PEAK / 1000))
    c.label((T_PEAK - 0.012, P_PEAK / 1000 + 0.15), rf"{P_PEAK / 1000:.2f}\ \mathrm{{kW}}", pos="left")
    ph.particle(c, (T_MIN, P_MIN / 1000))
    c.label((T_MIN, P_MIN / 1000), rf"{P_MIN / 1000:.2f}\ \mathrm{{kW}}", pos="below")
    c.segment((T_BOT, -2), (T_BOT, 5), color="muted", width=0.4, dash="dotted")
    c.text((T_BOT, -1.3), "bottom", pos="right")
    c.segment((T_OFF, -2), (T_OFF, 5), color="muted", width=0.4, dash="dotted")
    c.text((T_OFF, 1.0), "take-off", pos="right")
