"""F2, Chapter 2, fig:ins-rounding. A digital display that rounds to the step dx = 0.01 mm.

(a) The reading against the true value from 23.20 mm to 23.25 mm: a staircase of steps 0.01 mm high, each step
centred on the line where the reading equals the true value (asserted at the middle of each step). (b) The error,
reading minus true value: a sawtooth that stays between -a and +a, a = dx/2 = 0.005 mm (asserted on a fine grid).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DX = 0.01
A = DX / 2
X0, X1 = 23.20, 23.25
assert round(A, 3) == 0.005


def reading(x):
    return np.round(np.asarray(x) / DX) * DX


xs = np.linspace(X0, X1, 5001)
err = reading(xs) - xs
assert np.all(np.abs(err) <= A + 1e-9)
STEPS = [round(X0 + k * DX, 2) for k in range(6)]
for r in STEPS:
    assert abs(reading(r) - r) < 1e-9          # the middle of each step lies on the line reading = true value

ALT = ("Two graphs against the true value from 23.20 mm to 23.25 mm. (a) The reading: a staircase whose flat steps "
       "are 0.01 mm apart, with a dashed diagonal line where the reading equals the true value passing through the "
       "middle of each step, and a brace marking the height of one step labelled delta x. (b) The error, the "
       "reading minus the true value: a sawtooth that falls from +0.005 mm to -0.005 mm across each step and jumps "
       "back up, between two dashed lines at +a and -a.")

TICKS = [23.20, 23.21, 23.22, 23.23, 23.24, 23.25]
TLAB = ["23.20", "", "23.22", "", "23.24", ""]


@figure("f2-02-digital-interval", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def digital_interval(a, b):
    # (a) the staircase
    f = ph.Frame(a, (X0, X1), (X0, X1), box=(0, 0, 1.9, 1.5))
    f.axes("", "", xticks=TICKS, yticks=TICKS, xticklabels=TLAB, yticklabels=TLAB, grid=True, over=0.12)
    a.path([f(X0, X0), f(X1, X1)], color="muted", width=style.CTRL, dash="dashed")
    for r in STEPS:
        lo, hi = max(X0, r - A), min(X1, r + A)
        a.path([f(lo, r), f(hi, r)], color="accent", width=style.CURVE)
        if hi < X1:
            a.path([f(hi, r), f(hi, r + DX)], color="accent", width=style.CONSTR, dash="dotted")
    a.text(f((X0 + X1) / 2, X0) + (0, -0.28), "true value (mm)", pos="below")
    a.text(f(X0, X1) + (0, 0.14), "reading (mm)", pos="above right")
    a.brace(f(X1 - 1.5 * DX, X1 - 2 * DX) + (-0.03, 0), f(X1 - 1.5 * DX, X1 - DX) + (-0.03, 0), r"\delta x",
            amplitude=3.0)
    a.caption = "the reading"
    # (b) the sawtooth of the error
    g = ph.Frame(b, (X0, X1), (-0.008, 0.008), box=(0, 0, 1.9, 1.5))
    g.axes("", "", xticks=TICKS, yticks=[-0.005, 0, 0.005], xticklabels=TLAB,
           yticklabels=["-0.005", "0", "0.005"], grid=False, over=0.12)
    for y, name in ((A, "+a"), (-A, "-a")):
        b.path([g(X0, y), g(X1, y)], color="muted", width=style.CTRL, dash="dashed")
        b.label(g(X1, y), name, pos="right", gap=3)
    b.path([g(X0, 0), g(X1, 0)], color="light", width=style.GRID)
    for r in STEPS:
        lo, hi = max(X0, r - A), min(X1, r + A)
        b.path([g(lo, r - lo), g(hi, r - hi)], color="accent", width=style.CURVE)
        if hi < X1:
            b.path([g(hi, -A), g(hi, A)], color="accent", width=style.CONSTR, dash="dotted")
    b.text(g((X0 + X1) / 2, -0.008) + (0, -0.28), "true value (mm)", pos="below")
    b.text(g(X0, 0.008) + (0, 0.14), "error (mm)", pos="above right")
    b.caption = "the error"
