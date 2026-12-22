"""A1, Chapter 6, fig:dst-predict. Two photos of the same small field of stars, taken in January and in July, as
from a telescope with north up and east left.

A model, not real photos: 40 far stars at random places (a fixed seed), the same in both, and one near star that is
at a different place in July. Its shift is drawn some ten thousand times larger than that of any real star, so that
the reader can find it; the reader is asked which star it is and how far it moved.
"""

import numpy as np

import _a1_06 as k
from phb.figlib import WIDE, figure, style

RNG = np.random.default_rng(7)
FAR = [(x, y, m) for x, y, m in zip(RNG.uniform(0.05, 0.95, 40), RNG.uniform(0.05, 0.95, 40),
                                    RNG.uniform(1.5, 6.0, 40), strict=True)]
NEAR_JAN, NEAR_JUL = np.array([0.43, 0.56]), np.array([0.53, 0.56])
assert min(np.hypot(x - p[0], y - p[1]) for x, y, _ in FAR for p in (NEAR_JAN, NEAR_JUL)) > 0.08

ALT = ("Two square photos of the same field of about forty stars, one taken in January and one in July, with north up "
       "and east left. All the stars are at the same places in the two photos except one star near the middle, "
       "which is a little to the right in July.")


def photo(c, near, name: str):
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.AXIS, closed=True)
    for x, y, m in FAR:
        k.star(c, (x, y), m)
    k.star(c, near, 3.2)
    c.text((0.5, 1.0), name, pos="above", gap=3)


@figure("a1-06-predict", size=(WIDE, 2.0), panels=2, alt=ALT)
def predict(a, b):
    photo(a, NEAR_JAN, "January")
    photo(b, NEAR_JUL, "July")
