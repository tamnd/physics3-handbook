"""M1, Chapter 4, fig:lift-scale. The reading of a bathroom scale in a lift during a ride up.

A simulated run, not a measurement: a person of 70 kg stands on a scale that shows F_N/g in kg. The lift speeds up at
1.2 m/s^2 for 2 s, moves at 2.4 m/s for 6 s, and slows at 1.5 m/s^2 for 1.6 s, with smooth ends of 0.4 s to each
change of acceleration. The scale reads m (g + a_y)/g: 78.6 kg, 70 kg, then 59.3 kg. A noise of 0.3 kg is added to the
samples, ten each second.
"""

import math

from _m1_04 import G, Frame, Noise

from phb.figlib import FULL, figure, style

M = 70.0
PHASES = [(1.0, 3.0, 1.2), (9.0, 10.6, -1.5)]   # start, end, acceleration
assert abs(1.2 * 2.0 - 1.5 * 1.6) < 1e-12        # the lift stops at the end


def acc(t):
    a = 0.0
    for t0, t1, ax in PHASES:
        # a smooth step up at t0 and down at t1, each 0.4 s long
        s = min(max((t - t0) / 0.4 + 0.5, 0), 1) - min(max((t - t1) / 0.4 + 0.5, 0), 1)
        a += ax * s
    return a


def reading(t):
    return M * (G + acc(t)) / G


assert abs(reading(2.0) - 78.56) < 0.01 and abs(reading(9.8) - 59.30) < 0.01

ALT = ("A graph of the scale reading in kilograms against time from 0 to 12 seconds. The reading starts at 70, rises to "
       "about 78.6 while the lift speeds up from 1 to 3 seconds, returns to 70 while the lift moves at constant "
       "speed, falls to about 59.3 while the lift slows from 9 to 10.6 seconds, and returns to 70 when the lift stops. "
       "The samples scatter by about 0.3 kilograms.")


@figure("m1-04-lift-scale", size=(FULL, 2.3), alt=ALT)
def lift_scale(c):
    f = Frame(c, (0, 12), (50, 85), (0, 0, 10.0, 4.0))
    f.axes(xlabel="t\\,(\\mathrm{s})", ylabel="\\text{reading}\\,(\\mathrm{kg})", xticks=[0, 2, 4, 6, 8, 10, 12],
           yticks=[50, 60, 70, 80], yticklabels=["50", "60", "70", "80"])
    rng = Noise(7)
    ts = [0.1 * i for i in range(121)]
    c.curve([f(t, reading(t) + rng.normal(0.3)) for t in ts], color="series1", width=style.VECTOR)
    c.text(f(2.0, 80.5), "speeds up", pos="above", size="footnotesize")
    c.text(f(6.0, 71.5), "steady", pos="above", size="footnotesize")
    c.text(f(9.8, 57.5), "slows", pos="below", size="footnotesize")
    c.text(f(11.9, 51.5), "simulated run", pos="left", size="scriptsize", color="muted")
