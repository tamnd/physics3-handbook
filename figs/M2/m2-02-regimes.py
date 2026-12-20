"""M2, Chapter 2, fig:dmp-regimes. The three regimes from the same start.

The motion released from rest at x0, against omega0 t, for gamma/omega0 = 0.5 (weak damping), 2 (critical damping,
x = x0 (1 + omega0 t) e^(-omega0 t)) and 5 (strong damping), from the exact solutions of Section 2.3. Weak damping
crosses zero and swings; critical damping comes back first of the three without crossing; strong damping creeps.
The moving figure sets gamma/omega0 from 0 to 4 with a slider and shows the roots in the complex plane.
"""

import numpy as np
from _m2_02 import from_rest, rk4

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CASES = [(0.5, r"\gamma = 0.5\,\omega_0", "series1", "solid", 4.2, "below right"),
         (2.0, r"\gamma = 2\,\omega_0", "series2", "dashed", 2.3, "above right"),
         (5.0, r"\gamma = 5\,\omega_0", "series3", "dotted", 7.5, "above right")]
T = np.linspace(0, 12, 1201)
for g, *_ in CASES:          # the formulas of the text agree with a step-by-step integration
    _, xs, _ = rk4(1.0, g, 1.0, 0.0, 12.0, 12000)
    assert np.max(np.abs(xs[::10] - from_rest(T, 1.0, g))) < 1e-8

ALT = ("A graph of displacement against omega zero times t, from 0 to 12, for three dampings that start from rest "
       "at the same point. The weak damping, gamma equal to half of omega zero, dips below zero to about minus 0.4 "
       "and swings back and forth with shrinking swings. The critical damping, gamma equal to 2 omega zero, falls "
       "smoothly to zero without crossing it. The strong damping, gamma equal to 5 omega zero, falls slowly and "
       "is still at about 0.1 at the right edge.")


@figure("m2-02-regimes", size=(FULL, 2.5), alt=ALT)
def regimes(c):
    f = ph.Frame(c, (0, 12), (-0.5, 1.05), box=(0, -0.5 * 2.6, 8.0, 1.05 * 2.6))
    f.axes(r"\omega_0 t", r"x/x_0", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[-0.5, 0, 0.5, 1], xat=0, over=0.2)
    for g, name, col, dash, at, where in CASES:
        y = from_rest(T, 1.0, g)
        f.curve((T, y), color=col, dash=dash, width=style.CURVE)
        i = int(at * 100)
        c.label(f(T[i], y[i]), name, pos=where, color=col)
