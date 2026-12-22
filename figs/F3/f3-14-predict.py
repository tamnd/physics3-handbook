"""F3, Chapter 14, fig:fsr-predict. Two waves made of the same harmonics, with different phases.

(a) The partial sum of the square wave up to the harmonic 15: (4/pi) sum sin(n w t)/n over odd n. (b) The same
amplitudes as cosines, (4/pi) sum cos(n w t)/n: each harmonic is moved by a quarter of its own period. The peak of
(b) is (4/pi)(1 + 1/3 + ... + 1/15) = 2.574 against 1.180 for (a), but the mean of the square is the same, 0.975 A^2
(asserted), by Parseval's identity.
"""

import math

import numpy as np
from _f3_14 import partial

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-1, 1, 2001)
SA = partial("square", 15, T)
SB = sum(4 / (n * math.pi) * np.cos(2 * math.pi * n * T) for n in range(1, 16, 2))
assert abs(SA.max() - 1.180) < 1e-3 and abs(SB.max() - 2.574) < 1e-3
assert abs(np.mean(SA[:-1] ** 2) - np.mean(SB[:-1] ** 2)) < 1e-9 and abs(np.mean(SB[:-1] ** 2) - 0.975) < 1e-3

ALT = ("Two graphs of a signal over two periods. (a) A square wave with rounded corners and small ripples, between "
       "about plus and minus 1.2. (b) A signal made of the same eight sines, each shifted: it has a tall narrow "
       "spike up to 2.6 at the start of each period and a spike down to minus 2.6 in the middle, with small "
       "ripples between them.")


def panel(c, s, cap):
    f = ph.Frame(c, (-1, 1), (-2.8, 2.8), box=(0, 0, 2.3, 1.9))
    f.axes("", "", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(-2, -1, 0, 1, 2), xat=-2.8, yat=-1)
    c.path([f(-1, 0), f(1, 0)], color="light", width=style.GRID)
    c.label(f(-1, 2.8) + (0, 0.2), r"s/A", pos="right", gap=2)
    c.label(f(1, -2.8) + (0.25, 0), r"t/T", pos="right", gap=2)
    f.curve((T, s), color="accent", width=style.CURVE)
    c.caption = cap


@figure("f3-14-predict", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def predict(a, b):
    panel(a, SA, "sines")
    panel(b, SB, "the same harmonics, shifted")
