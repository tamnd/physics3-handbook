"""E1, Chapter 11, fig:lac-rlc-decay. The ringing of ex:lac-ringing: L = 10 mH and C = 1.0 uF, so w0 = 1.0e4 rad/s
and f0 = 1.59 kHz. (a) R = 2.0 ohm: gamma = R/(2L) = 100 /s and Q = 50; the amplitude falls as exp(-gamma t) (dashed
envelope) and after 10 ms it is exp(-1) = 0.37 of its first value. (b) R = 20 ohm: gamma = 1000 /s and Q = 5; the
ringing is gone after a few cycles."""

import math

import numpy as np
from _e1_11 import rlc_charge

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, C = 10e-3, 1.0e-6
W0 = 1 / math.sqrt(L * C)
CASES = [(2.0, 10.0), (20.0, 3.0)]          # (R in ohm, the end of the plot in ms)
assert round(W0) == 10000 and round(W0 / (2 * math.pi), 1) == 1591.5
for R, _ in CASES:
    g = R / (2 * L)
    assert round(W0 / (2 * g)) == {2.0: 50, 20.0: 5}[R]

ALT = ("Two graphs of the charge over its first value against time in milliseconds. In the first, for a quality "
       "factor of 50, the charge swings up and down about sixteen times in 10 milliseconds, inside a dashed envelope "
       "that falls slowly to about 0.37. In the second, for a quality factor of 5, the swings die away within about 3 "
       "milliseconds.")


def panel(c, R, tmax, cap):
    g = R / (2 * L)
    f = ph.Frame(c, (0, tmax), (-1.0, 1.1), box=(0, 0, 3.0, 2.2))
    step = 2 if tmax > 5 else 1
    f.axes("t", "q/q_0", xunit="ms", xticks=list(range(0, int(tmax) + 1, step)), yticks=[-1, 0, 1], xat=0)
    ts = np.linspace(0, tmax, 2001)
    f.curve((ts, rlc_charge(ts * 1e-3, g, W0)), color="accent", width=style.VECTOR)
    f.curve((ts, np.exp(-g * ts * 1e-3)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((ts, -np.exp(-g * ts * 1e-3)), color="ink", width=style.CTRL, dash="dashed")
    c.caption = cap


@figure("e1-11-rlc-decay", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def rlc_decay(a, b):
    panel(a, 2.0, 10.0, r"$R = 2.0\ \Omega$, $Q = 50$")
    panel(b, 20.0, 3.0, r"$R = 20\ \Omega$, $Q = 5$")
