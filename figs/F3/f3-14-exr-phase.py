"""F3, Chapter 14, fig:fsr-exr-phase. Two signals with the same harmonic amplitudes and different phases.

(a) sin x + (1/3) sin 3x and (b) sin x - (1/3) sin 3x over one period, each with its two harmonics (dashed). Both have
the mean square 5/9; the peaks are 0.943 (a) and 4/3 (b) (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 2 * math.pi, 1201)
S1 = np.sin(X) + np.sin(3 * X) / 3
S2 = np.sin(X) - np.sin(3 * X) / 3
assert abs(S1.max() - 0.9428) < 1e-4 and abs(S2.max() - 4 / 3) < 1e-6
assert abs(np.mean(S1[:-1] ** 2) - 5 / 9) < 1e-6 and abs(np.mean(S2[:-1] ** 2) - 5 / 9) < 1e-6

ALT = ("Two graphs over one period from 0 to 2 pi. In each, two dashed curves show sin x and one third of sin 3x, "
       "and the accent curve is their sum or difference. (a) The sum has flattened tops, close to a square wave. "
       "(b) The difference has a sharp peak in the middle of each half period.")


def panel(c, sign, cap):
    f = ph.Frame(c, (0, 2 * math.pi), (-1.45, 1.45), box=(0, 0, 2.2, 1.5))
    f.axes("", "", xticks=(0, math.pi, 2 * math.pi), yticks=(-1, 0, 1),
           xticklabels=("0", r"\pi", r"2\pi"), xat=-1.45)
    c.path([f(0, 0), f(2 * math.pi, 0)], color="light", width=style.GRID)
    c.label(f(2 * math.pi, -1.45) + (0.2, 0), r"x", pos="right", gap=2)
    f.curve((X, np.sin(X)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((X, sign * np.sin(3 * X) / 3), color="ink", width=style.CTRL, dash="dashed")
    f.curve((X, np.sin(X) + sign * np.sin(3 * X) / 3), color="accent", width=style.VECTOR)
    c.caption = cap


@figure("f3-14-exr-phase", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def phase(a, b):
    panel(a, 1.0, r"$\sin x + \tfrac{1}{3}\sin 3x$")
    panel(b, -1.0, r"$\sin x - \tfrac{1}{3}\sin 3x$")
