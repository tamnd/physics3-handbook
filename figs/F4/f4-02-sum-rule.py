"""F4, Chapter 2, fig:ctr-sum-rule. Lines of the same strength and different widths.

chi = omega_p^2/(omega_0^2 - omega^2 + 2 i gamma omega) with omega_p = 0.6 omega_0, for gamma = 0.02 omega_0 (solid),
0.05 omega_0 (dashed) and 0.15 omega_0 (dotted), all ink. (a) chi'' = -Im chi against omega/omega_0 from 0 to 3; the
peaks, omega_p^2/(2 gamma omega_0) = 9.0, 3.6 and 1.2 (asserted to 0.01), are cut off at 4. (b) The running weighted
area int_0^omega omega' chi'' d omega' as a fraction of (pi/2) omega_p^2, by the trapezoid rule on a grid of step
1e-4: at omega = omega_0 it is 0.4715, 0.4415 and 0.3753, at 1.5 omega_0 0.9745, 0.9365 and 0.8155, and at
3 omega_0 0.9908, 0.9770 and 0.9314 (asserted to 1e-3); on a grid that goes on to 2000 omega_0 the totals are 1 to
1e-3 (asserted). The curves are drawn through every tenth point of the grid.
"""

import math

import numpy as np
from _f4_02 import clip

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WP = 0.6
LINES = [(0.02, "solid"), (0.05, "dashed"), (0.15, "dotted")]
STEP = 1e-4
W = np.arange(0, 30001) * STEP


def chi2(w, g):
    return -(WP ** 2 / (1 - w * w + 2j * g * w)).imag


def running(g, w):
    y = w * chi2(w, g)
    return np.concatenate([[0.0], np.cumsum((y[1:] + y[:-1]) / 2) * STEP]) / (math.pi / 2 * WP ** 2)


RUN = {g: running(g, W) for g, _ in LINES}
WANT = {0.02: (0.4715, 0.9745, 0.9908), 0.05: (0.4415, 0.9365, 0.9770), 0.15: (0.3753, 0.8155, 0.9314)}
for g, _ in LINES:
    assert abs(chi2(W, g).max() - WP ** 2 / (2 * g)) < 0.01
    got = [float(np.interp(x, W, RUN[g])) for x in (1.0, 1.5, 3.0)]
    assert all(abs(u - v) < 1e-3 for u, v in zip(got, WANT[g]))
    big = np.concatenate([W, np.linspace(3.0, 2000.0, 400001)[1:]])
    assert abs(np.trapezoid(big * chi2(big, g), big) / (math.pi / 2 * WP ** 2) - 1) < 1e-3

ALT = ("(a) Three peaks against the frequency from 0 to 3 times the line frequency, all centred at 1: a tall narrow "
       "solid one, a dashed one of middle width and a low wide dotted one; the tops of the two taller ones are cut "
       "off at 4. (b) Their running areas, weighted by the frequency, as a fraction of the sum rule: each climbs from "
       "0 through about a half at the line to near 1 by 3, the narrow line in a sharp step and the wide one more "
       "slowly.")


@figure("f4-02-sum-rule", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def sum_rule(a, b):
    f = ph.Frame(a, (0, 3), (0, 4), box=(0, 0, 2.4, 1.8))
    f.axes("\\omega/\\omega_0", "\\chi''", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3, 4], grid=False)
    for g, dash in LINES:
        for q in clip(f, W[::10], chi2(W[::10], g)):
            a.path(q, color="ink", width=style.CURVE, dash=dash)
    a.caption = "three widths"

    h = ph.Frame(b, (0, 3), (0, 1.1), box=(0, 0, 2.4, 1.8))
    h.axes("\\omega/\\omega_0", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    b.path([h(0, 1), h(3, 1)], color="light", width=style.GRID)
    for g, dash in LINES:
        h.curve((W[::10], RUN[g][::10]), color="ink", width=style.CURVE, dash=dash)
    b.caption = "the weighted area"
