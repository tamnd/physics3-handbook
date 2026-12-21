"""M1, Chapter 1, fig:lab-sound-record. The sound of one drop from 1.00 m, for Lab lab:free-fall-g.

A simulated microphone signal: a burst at the hit of the ruler (t = 0.050 s) and a burst at the landing, a fall time
sqrt(2 H / g) later with H = 1.00 m and g = 9.787 m/s^2 (Hanoi). Each burst is a damped oscillation; the room noise is
small (seeded). The threshold of the acoustic stopwatch is the dashed line.
"""

import math
import random

from _m1_01 import Frame

from phb.figlib import figure, style

H, G, T_HIT = 1.00, 9.787, 0.050
T_FALL = math.sqrt(2 * H / G)
assert abs(T_FALL - 0.452) < 0.0005
THR = 0.35
rng = random.Random(11)


def burst(t, t0, amp, f=900.0, tau=0.010):
    if t < t0:
        return 0.0
    return amp * math.exp(-(t - t0) / tau) * math.sin(2 * math.pi * f * (t - t0))


def signal(t):
    return burst(t, T_HIT, 0.8) + burst(t, T_HIT + T_FALL, 0.95, 700.0, 0.014) + rng.gauss(0, 0.02)


TS = [k / 8000 for k in range(int(0.6 * 8000) + 1)]
SIG = [signal(t) for t in TS]

ALT = ("A simulated record, not a measurement. "
       "A graph of the sound signal against time from 0 to 0.6 seconds. The signal is flat and small except for two "
       "short bursts, one at 0.05 seconds, the hit of the ruler, and one at 0.50 seconds, the landing of the ball. A "
       "dashed horizontal line marks the threshold. An arrow between the two bursts is marked 0.452 seconds.")


@figure("m1-01-lab-sound-record", size=(3.2, 2.0), alt=ALT)
def record(c):
    f = Frame(c, (0, 0.62), (-1.3, 1.5), (0, 0, 9.0, 4.6))
    f.axes(ylabel="\\text{signal}", xticks=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6], yticks=[], xat=-1.3)
    c.path([f(0, THR), f(0.6, THR)], color="ink", width=style.CTRL, dash="dashed")
    c.curve([f(t, s) for t, s in zip(TS, SIG)], color="series1", width=style.CTRL)
    y = 1.25
    c.arrow(f(T_HIT, y), f(T_HIT + T_FALL, y), color="ink", both=True)
    c.label(f(T_HIT + T_FALL / 2, y), f"\\Delta t = {T_FALL:.3f}\\,\\mathrm{{s}}", pos="above", gap=2)
    c.label(f(T_HIT, 0.75), "\\text{hit}", pos="right", gap=2.5)
    c.label(f(T_HIT + T_FALL, 0.75), "\\text{landing}", pos="left", gap=2.5)
    c.label(f(0.3, THR), "\\text{threshold}", pos="above", gap=1.5)
