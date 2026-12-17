"""M1, Chapter 1, fig:sampling-grid. A landing of 20 ms read at 400 Hz and at 50 Hz.

The model pulse is a half sine of height 40 m/s^2 from 43 ms to 63 ms. The 400 Hz samples (every 2.5 ms) put 8 points
in the pulse. The 50 Hz samples (every 20 ms, at 0, 20, 40, 60 and 80 ms) put one point in it, at 60 ms, at 45 percent of
the height and 7 ms after the peak.
"""

import math

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style

T0, W, A = 43.0, 20.0, 40.0


def pulse(t):
    return A * math.sin(math.pi * (t - T0) / W) if T0 <= t <= T0 + W else 0.0


FAST = [2.5 * k for k in range(41)]
SLOW = [20.0 * k for k in range(6)]
assert sum(1 for t in FAST if T0 < t < T0 + W) == 8
assert [t for t in SLOW if T0 < t < T0 + W] == [60.0] and abs(pulse(60.0) / A - 0.45) < 0.01

ALT = ("A graph of acceleration against time from 0 to 100 milliseconds. A grey pulse 20 milliseconds wide and 40 "
       "metres per second squared high. Filled points every 2.5 milliseconds follow the pulse, with eight points on "
       "it. Open points every 20 milliseconds lie at zero except one at 60 milliseconds, at less than half the "
       "height of the pulse.")


@figure("m1-01-sampling-grid", size=(WIDE, 2.4), alt=ALT)
def sampling(c):
    f = Frame(c, (0, 104), (-3, 45), (0, 0, 9.0, 4.2))
    f.axes(xlabel="t\\,(\\mathrm{ms})", ylabel="a\\,(\\mathrm{m/s^2})", xticks=[20, 40, 60, 80, 100],
           yticks=[20, 40])
    c.curve(f.fn(pulse, 0, 100, 400), color="muted", width=style.CURVE)
    for t in FAST:
        c.point(f(t, pulse(t)), color="series1", r=1.3)
    for t in SLOW:
        c.point(f(t, pulse(t)), color="series2", hollow=True, r=2.4)
    c.label(f(72, 36), "\\bullet\\ 400\\,\\mathrm{Hz}", pos="right", size="footnotesize", color="series1")
    c.label(f(72, 28), "\\circ\\ 50\\,\\mathrm{Hz}", pos="right", size="footnotesize", color="series2")
