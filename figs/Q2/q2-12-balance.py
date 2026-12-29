"""Q2, Chapter 12, fig:vwk-balance. The levels of a box with weights for two guesses, and their balance points.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import near  # noqa: E402

CASES = (((0.80, 0.14, 0.06, 0), "a good guess"), ((0.30, 0.25, 0.25, 0.20), "a poor guess"))
MEANS = [sum(p * n * n for n, p in enumerate(ps, 1)) for ps, _ in CASES]
assert near(MEANS[0], 1.90, 1e-9) and near(MEANS[1], 6.75, 1e-9) and all(near(sum(ps), 1, 1e-9) for ps, _ in CASES)
ALT = ("Two pictures with the four lowest levels of a box, at the heights 1, 4, 9 and 16. On each level hangs a disc whose area is its share. "
       "Picture a: a large disc on the lowest level and two small ones above it. A red arrow marks the mean at 1.9, a little above "
       "the lowest level. Picture b: four discs of nearly equal size. The red arrow stands at 6.75.")


@figure("q2-12-balance", size=(FULL, 3.0), panels=2, share=True, alt=ALT)
def balance(a, b):
    k = 0.32
    for c, (ps, name), mean in zip((a, b), CASES, MEANS):
        for n, p in enumerate(ps, 1):
            y = k * n * n
            c.segment((0, y), (3.6, y), color="ink", width=style.VECTOR)
            c.label((-0.05, y), f"E_{n}", pos="left", gap=3)
            if p:
                c.circle((1.8, y), 0.62 * math.sqrt(p), color="ink", fill="muted", width=style.CTRL)
        c.arrow((4.6, k * mean), (3.7, k * mean), color="accent", width=style.VECTOR)
        c.label((4.6, k * mean), r"\langle E\rangle", pos="right", color="accent", gap=3)
        c.view(-0.7, 5.5, -0.35, 5.6)
        c.caption = name
