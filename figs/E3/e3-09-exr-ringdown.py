"""E3, Chapter 9, fig:fpi-exr-ringdown (exr:fpi-ringdown). The power that leaks out of a cavity 0.50 m long with two
mirrors of R = 0.9999 after a short pulse, against the time t in microseconds, 0 to 60, on a logarithmic scale of
P/P_0 from 1 down to 0.005 (the frame holds log10(P/P_0); the ticks are labelled 1, 0.1, 0.01, with bare ticks at
2 to 9 times each power of ten). Two straight lines: the empty cavity, P/P_0 = exp(-t/tau_0) with
tau_0 = 2L / (c (1 - R^2)) = 16.68 us (asserted, not printed: the reader finds it), and the cavity filled with a gas
that absorbs, exp(-t/tau) with tau = 12.0 us (given in the exercise, printed).
"""

import math

import numpy as np

from _e3_07 import W
from _e3_09 import C
from phb.figlib import figure, style
from phb.figlib import physics as ph

L_CAV, R = 0.50, 0.9999
TAU0 = 2 * L_CAV / (C * (1 - R ** 2)) * 1e6         # us
TAU = 12.0
assert round(TAU0, 2) == 16.68 and TAU < TAU0
YMIN = math.log10(0.005)
assert math.exp(-60 / TAU) > 0.005                  # the gas line stays in the frame

MAJOR = [0, -1, -2]
MINOR = [math.log10(k * 10.0 ** -j) for j in (1, 2, 3) for k in range(2, 10) if k * 10.0 ** -j >= 0.005 - 1e-12]
MINOR = [y for y in MINOR if y < 0]

ALT = ("A graph of the power that leaks out of a cavity after a short pulse, against the time from 0 to 60 "
       "microseconds, on a logarithmic scale from 1 down to 0.005. Two straight lines fall from 1 at the start. "
       "The upper, less steep line is the empty cavity, with the storage time tau 0. The lower, steeper line is the "
       "cavity filled with a gas that absorbs, with the storage time tau = 12.0 microseconds.")


def lg(p):
    return np.log10(np.asarray(p, float))


@figure("e3-09-exr-ringdown", size=(W(0.75), 1.9), alt=ALT)
def exr_ringdown(c):
    f = ph.Frame(c, (0, 60), (YMIN, 0), box=(0.0, 0.0, 3.2, 1.45))
    ticks = MAJOR + MINOR
    labels = ["1", "0.1", "0.01"] + [""] * len(MINOR)
    f.axes("t", r"P/P_0", r"\text{µs}", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=ticks, yticklabels=labels,
           grid=False)
    ts = np.array([0.0, 60.0])
    f.curve((ts, -ts / TAU0 / math.log(10)), color="ink", width=style.VECTOR)
    f.curve((ts, -ts / TAU / math.log(10)), color="accent", width=style.VECTOR)
    c.text(f(36, -36 / TAU0 / math.log(10)), r"empty, $\tau_0$", pos="above right", gap=3)
    c.text(f(6, -1.55), r"gas, $\tau = 12.0\ \text{µs}$", pos="right", gap=0)
