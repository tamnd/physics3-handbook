"""Q2, Chapter 11, fig:ptb-cloud. The ground state of hydrogen in a field of 0.05 atomic units, in first order.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near, tones  # noqa: E402

F = 0.05  # e E a0 / 2 E_R
BOX = (-4.0, 4.0, -4.0, 4.0)
assert near(F * 2 * 13.605693 / 5.29177e-11, 2.6e10, 0.05e10)


def old(x, z):
    return math.exp(-2 * math.hypot(x, z))


def new(x, z):
    return old(x, z) * (1 - F * z * (1 + math.hypot(x, z) / 2)) ** 2


GREY = [(at, "ink", k) for at, k in ((0.004, 0.92), (0.012, 0.82), (0.035, 0.7), (0.1, 0.55), (0.25, 0.4), (0.5, 0.25))]
ALT = ("Three pictures around a proton. Picture a: a round cloud, dark in the middle and paler outward. Picture b: the "
       "same cloud, but its outer part hangs down below the proton, and an arrow for the field points up. Picture c: a red "
       "patch below the proton and a grey patch of the same shape above it.")


@figure("q2-11-cloud", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def cloud(a, b, c):
    tones(a, old, BOX, GREY)
    tones(b, new, BOX, GREY)
    for sign, color in ((1, "accent"), (-1, "ink")):
        tones(c, lambda x, z: sign * (new(x, z) - old(x, z)), BOX, [(at, color, k) for at, k in ((0.002, 0.85), (0.008, 0.6), (0.018, 0.35))])  # noqa: B023
    for p, name in ((a, "without a field"), (b, "with a field"), (c, "the difference")):
        p.point((0, 0), color="ink", r=1.2)
        p.view(-4.2, 4.2, -4.0, 3.6)
        p.caption = name
    a.segment((1.6, -3.5), (3.6, -3.5), color="ink", width=style.VECTOR)
    a.label((2.6, -3.5), "2a_0", pos="above", gap=3)
    b.arrow((3.4, -1.0), (3.4, 1.6), color="ink", width=style.VECTOR)
    b.label((3.4, 1.6), r"\mathcal{E}", pos="above", gap=3)
