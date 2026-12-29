"""Q2, Chapter 9, fig:spn-two-arrows. Two spins as arrows, in a triplet state and in the singlet state.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

LONG = math.sqrt(3) / 2  # both spins, in units of hbar
HALF = math.acos(1 / 3) / 2  # the scalar product is 1/4, a third of the square of the length
assert near(math.degrees(2 * HALF), 70.5, 1) and near(2 * LONG * math.cos(HALF), math.sqrt(2), 9)
ALT = ("Picture a: two black arrows of the same length start at one point, with an angle of 70.5 degrees between them. A red arrow is "
       "their sum, and it is longer than each of them. Picture b: two arrows of the same length point in opposite directions, up and "
       "down. Their sum is zero.")


@figure("q2-09-two-arrows", size=(0.9 * FULL, 2.3), panels=2, share=False, alt=ALT)
def two_arrows(a, b):
    ends = [(s * LONG * math.sin(HALF), LONG * math.cos(HALF)) for s in (-1, 1)]
    for k, p in enumerate(ends):
        a.arrow((0, 0), p, color="ink", width=style.CURVE)
        a.segment(p, (0, math.sqrt(2)), color="muted", width=style.CTRL, dash="dashed")
        a.label(p, rf"\mathbf{{S}}_{k + 1}", pos="left" if k == 0 else "right", size="footnotesize", gap=4)
    a.arrow((0, 0), (0, math.sqrt(2)), color="accent", width=style.CURVE)
    a.label((0, math.sqrt(2)), r"\mathbf{S}", pos="above", size="footnotesize", gap=3, color="accent")
    a.path([(0.24 * math.sin(t * HALF / 9), 0.24 * math.cos(t * HALF / 9)) for t in range(-9, 10)], color="ink", width=style.AXIS)
    a.label((0.2, 0.12), r"70.5^\circ", pos="right", size="footnotesize", gap=3)
    a.view(-1.3, 1.3, -0.15, 1.7)
    b.arrow((0, 0.775), (0, 0.775 + LONG), color="ink", width=style.CURVE)
    b.arrow((0, 0.775), (0, 0.775 - LONG), color="ink", width=style.CURVE)
    b.label((0, 1.35), r"\mathbf{S}_1", pos="right", size="footnotesize", gap=4)
    b.label((0, 0.2), r"\mathbf{S}_2", pos="right", size="footnotesize", gap=4)
    b.point((0, 0.775), color="accent")
    b.label((0, 0.775), r"\mathbf{S} = 0", pos="left", size="footnotesize", gap=5, color="accent")
    b.view(-1.3, 1.3, -0.15, 1.7)
    a.caption, b.caption = "triplet", "singlet"
