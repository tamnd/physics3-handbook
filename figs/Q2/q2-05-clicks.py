"""Q2, Chapter 5, fig:brk-clicks. Forty photons at each of five angles of the film. SIMULATED: each photon passes with the
chance of eq:brk-pass, drawn by a generator with a fixed seed.
"""

import os
import random
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, passes  # noqa: E402

DRAW = random.Random(7)
ROWS = [(t, [DRAW.random() < passes(ket(t), (1, 0)) for _ in range(40)]) for t in (0, 30, 45, 70, 90)]
print([sum(d) for _, d in ROWS])
ALT = ("Five rows of forty small dots, one row for each angle of the film. At 0 degrees all forty dots are "
       "filled. At 30, 45 and 70 degrees filled dots and rings follow each other without a pattern, with 29, 21 "
       "and 4 filled dots. At 90 degrees all forty are rings.")


@figure("q2-05-clicks", size=(FULL, 1.75), alt=ALT)
def clicks(c):
    for i, (t, dots) in enumerate(ROWS):
        y = -0.62 * i
        c.text((-2.2, y), f"({'abcde'[i]})", pos="center", size="footnotesize")
        c.label((-0.65, y), rf"{t}^\circ", pos="left", size="footnotesize")
        for j, on in enumerate(dots):
            c.point((0.5 * j, y), color="accent" if on else "muted", hollow=not on, r=1.9)
        c.label((20.1, y), str(sum(dots)), pos="right", size="footnotesize")
