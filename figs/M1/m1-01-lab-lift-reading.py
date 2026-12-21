"""M1, Chapter 1, fig:lab-lift-reading. A simulated record of a lift ride up 24 m, for Lab lab:lift-height.

The lift rests for 3 s, speeds up at 1.0 m/s^2 for 1.5 s to 1.5 m/s, moves at 1.5 m/s for 14.5 s and slows down at
1.0 m/s^2 for 1.5 s: it goes up 1.125 + 21.75 + 1.125 = 24 m. The phone reads R = R0 + a with R0 = 9.83 m/s^2 (g and a
small offset) and a noise of 0.03 m/s^2, 50 samples each second (seeded). The pressure falls by rho g h with
rho = 1.2 kg/m^3 and g = 9.81 m/s^2 from 1008.00 hPa, with a noise of 0.01 hPa, 5 samples each second.
"""

import random

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style

F0, A, T0, TA, TC, T1 = 9.83, 1.0, 3.0, 1.5, 14.5, 25.0
VMAX = A * TA
P0, RHO, G = 1008.00, 1.2, 9.81


def acc(t):
    if T0 <= t < T0 + TA:
        return A
    if T0 + TA + TC <= t < T0 + 2 * TA + TC:
        return -A
    return 0.0


def height(t):
    if t < T0:
        return 0.0
    if t < T0 + TA:
        return 0.5 * A * (t - T0) ** 2
    h1 = 0.5 * A * TA ** 2
    if t < T0 + TA + TC:
        return h1 + VMAX * (t - T0 - TA)
    h2 = h1 + VMAX * TC
    if t < T0 + 2 * TA + TC:
        u = t - T0 - TA - TC
        return h2 + VMAX * u - 0.5 * A * u ** 2
    return 2 * h1 + VMAX * TC


HTOP = height(T1)
DP = RHO * G * HTOP / 100  # hPa
assert abs(HTOP - 24.0) < 1e-9 and abs(DP - 2.83) < 0.005
rng = random.Random(7)
REC = [(k / 50, F0 + acc(k / 50) + rng.gauss(0, 0.03)) for k in range(int(T1 * 50) + 1)]
PRES = [(k / 5, P0 - RHO * G * height(k / 5) / 100 + rng.gauss(0, 0.01)) for k in range(int(T1 * 5) + 1)]

ALT = ("A simulated record, not a measurement. "
       "Two graphs on one time axis from 0 to 25 seconds. Top: the reading of the accelerometer, which stays near "
       "9.83 metres per second squared, a dashed line, except for a step up to 10.8 from 3 to 4.5 seconds and a step "
       "down to 8.8 from 19 to 20.5 seconds. Bottom: the pressure in hectopascals, which falls steadily from 1008.00 "
       "to 1005.17 between 3 and 20.5 seconds and is flat before and after.")


@figure("m1-01-lab-lift-reading", size=(WIDE, 3.4), alt=ALT)
def lift(c):
    fa = Frame(c, (0, 26), (8.4, 11.2), (0, 6.0, 9.0, 9.0))
    fp = Frame(c, (0, 26), (1004.8, 1008.4), (0, 0, 9.0, 4.6))
    ticks = [5, 10, 15, 20, 25]
    fa.axes(ylabel="R_z\\,(\\mathrm{m/s^2})", xticks=ticks, xticklabels=[""] * 5, yticks=[9, 10, 11], xat=8.4)
    c.path([fa(0, F0), fa(T1, F0)], color="ink", width=style.CTRL, dash="dashed")
    c.curve([fa(t, f) for t, f in REC], color="series1", width=style.CTRL)
    c.label(fa(T1, F0), "R_0", pos="right", gap=2)
    fp.axes(ylabel="p\\,(\\mathrm{hPa})", xticks=ticks, yticks=[1005, 1006, 1007, 1008],
            yticklabels=["1005", "1006", "1007", "1008"], xat=1004.8)
    for t, p in PRES:
        c.point(fp(t, p), color="series2", r=0.9)
