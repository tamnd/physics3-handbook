"""Q2, Chapter 13, fig:tdp-band-levels. One start state beside a band of final states, and how the first order fills the band.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import HBAR, near  # noqa: E402

W, EPS, SHORT = 0.050, 0.10, 1.0  # µeV, µeV, ns


def filled(e, t):
    """The probability of a final state at the energy e after t nanoseconds, in first order."""
    return (W * t / HBAR * (math.sin(e * t / 2 / HBAR) / (e * t / 2 / HBAR))) ** 2


BAND = [(k - 39.5) * EPS for k in range(80)]
assert near(filled(0.001, 3) / filled(0.001, 1), 9, 2) and near(filled(0.001, 3), 0.052, 3)
ALT = ("Picture a: on the left one level, the start state. On the right a stack of many levels close together, below and above it. Thin red lines go from the start state "
       "to some of them, with the letter w. The letter epsilon marks the distance of two neighbours. Picture b: the probability of each "
       "final state against its energy from minus 4 to 4 micro-electronvolts. The black dots, after 1 nanosecond, form a low wide hill. The red dots, after 3 nanoseconds, form a peak in the "
       "middle that is nine times as high and a third as wide.")


@figure("q2-13-band-levels", size=(FULL, 2.7), panels=2, share=False, ratios=(2, 3), alt=ALT)
def band_levels(a, b):
    a.segment((0, 0), (1.1, 0), color="ink", width=style.CURVE)
    a.label((0.55, 0), "E_i", pos="above", gap=4)
    ys = [0.24 * (k - 6.5) for k in range(14)]
    for y in ys:
        a.segment((2.5, y), (3.6, y), color="ink", width=style.VECTOR)
    for y in ys[2:12:3] + [ys[7]]:
        a.segment((1.15, 0), (2.45, y), color="accent", width=style.AXIS)
    a.label((1.75, 0.66), "w", pos="above", color="accent", gap=3)
    ph.dimension(a, (3.78, ys[11]), (3.78, ys[10]), "", ext=False)
    a.label((3.78, (ys[10] + ys[11]) / 2), r"\varepsilon", pos="right", gap=5)
    a.label((3.05, ys[-1]), "E_k", pos="above", gap=4)
    a.view(-0.1, 4.2, -1.9, 2.1)
    f = ph.Frame(b, (-4, 4), (0, 0.056), box=(0, 0, 5.4, 3.3))
    f.axes(r"E_k - E_i\;(\mu\mathrm{eV})", "P_k", "", "", xticks=(-4, -2, 0, 2, 4), yticks=(0, 0.02, 0.04), over=(0.2, 0.15))
    for t, col in ((3 * SHORT, "accent"), (SHORT, "ink")):
        for e in BAND:
            f.point(e, filled(e, t), color=col, r=1.3)
    b.label(f(0.55, 0.036), "3t", pos="right", color="accent", gap=6)
    b.label(f(2.0, 0.0045), "t", pos="above", gap=6)
    a.caption, b.caption = "the levels", "the final states"
