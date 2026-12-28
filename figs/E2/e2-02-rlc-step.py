"""E2, Chapter 2, fig:sig-rlc-step. The step response of the RLC low-pass of Example ex:sig-bandpass: the voltage of
the capacitor per volt of the step, over the first millisecond, for R = 100, 316 and 1000 ohm.

Q = 3.16: gamma = 5000 /s, omega_d = 31225 rad/s, the first top 1.60 at pi/omega_d = 0.101 ms, the period 201 us.
Q = 1.00: gamma = 15800 /s, the top 1.16 at 0.115 ms. Q = 0.316: over-damped, the slow root -11270 /s, no overshoot.
"""

import math

from _e2_02 import R_RLC, W0, step2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 10.0e-3
STYLES = (("ink", "solid"), ("accent", "solid"), ("ink", "dashed"))


def top(r: float) -> tuple[float, float]:
    """The time (ms) and the height of the first top of the under-damped response."""
    g = r / (2 * L)
    wd = math.sqrt(W0 * W0 - g * g)
    return 1e3 * math.pi / wd, 1 + math.exp(-math.pi * g / wd)


TOPS = [top(r) for r in R_RLC[:2]]
assert [round(v, 2) for _, v in TOPS] == [1.60, 1.16]
assert round(2 * TOPS[0][0] * 1e3) == 201
assert max(step2(k * 1e-6, R_RLC[2]) for k in range(1, 3000)) < 1.0

ALT = ("A graph of the voltage of the capacitor in volts against time in milliseconds, from 0 to 1 millisecond, "
       "after a step of 1 volt, with three curves. All start at 0 with a flat slope. The solid curve, Q of 3.16, "
       "shoots up to 1.60 volts at about 0.1 millisecond, then rings above and below 1 volt with a period of about "
       "0.2 millisecond, the swings dying away over the millisecond. The coloured curve, Q of 1.00, rises to 1.16 "
       "volts, dips a little below 1 and settles. The dashed curve, Q of 0.316, creeps up to 1 volt with no "
       "overshoot and is there by about half a millisecond.")


@figure("e2-02-rlc-step", size=(FULL, 2.0), alt=ALT)
def rlc_step(c):
    f = ph.Frame(c, (0, 1), (0, 1.8), box=(0, 0, 4.2, 1.5))
    f.axes("t", "V_C", "ms", "V", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=[0, 0.5, 1, 1.5],
           yticklabels=["0", "0.5", "1", "1.5"])
    c.path([f(0, 1), f(1, 1)], color="light", width=style.GRID)
    for r, (col, dash) in zip(R_RLC, STYLES):
        f.curve(lambda t, r=r: step2(t * 1e-3, r), 0, 1, color=col, dash=dash,
                width=style.CURVE if col == "accent" else style.VECTOR * 1.25, n=800)
    (t1, v1), (t2, v2) = TOPS
    f.point(t1, v1, r=1.5)
    c.label(f(t1, v1), r"1.60\ \mathrm{V}", pos="right", size="footnotesize")
    # the second top is crowded by the first curve: its name stands up and to the right, with a leader
    f.point(t2, v2, r=1.5)
    c.path([f(t2, v2), f(0.2, 1.42)], color="accent", width=style.CONSTR)
    c.label(f(0.2, 1.42), r"1.16\ \mathrm{V}", pos="right", size="footnotesize", color="accent")
