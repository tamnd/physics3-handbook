"""Q2, Chapter 6, fig:cmt-films. Two films at 0 and 45 degrees in both orders, for photons with the direction 0 degrees.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import film, ket, near, passes  # noqa: E402

assert near(passes(ket(45), ket(0)), 0.5, 12)
ALT = ("Two beams with two films each. In picture a the film with the level axis comes first. The numbers along the beam are "
       "1, 1 and one half, and the arrows of the photons are level, level and slanted. In picture b the film with the "
       "slanted axis comes first. The numbers are 1, one half and one quarter, and the arrows are level, slanted and level.")


def row(c, angles, parts):
    c.arrow((0, 0), (5.6, 0), color="muted", width=style.VECTOR)
    for x, t in zip((1.7, 3.7), angles):
        film(c, x, t, name=rf"{t}^\circ")
    for x, t, n in zip((0.75, 2.7, 4.75), (0, *angles), parts):
        u, v = ket(t)
        c.arrow((x - 0.32 * u, 0.75 - 0.32 * v), (x + 0.32 * u, 0.75 + 0.32 * v), color="accent", width=style.VECTOR)
        c.label((x, 0), n, pos="below", size="footnotesize", gap=5)
    c.view(-0.1, 5.8, -1.15, 1.2)


@figure("q2-06-films", size=(FULL, 1.6), panels=2, share=True, alt=ALT)
def films(a, b):
    row(a, (0, 45), ("1", "1", r"\frac12"))
    row(b, (45, 0), ("1", r"\frac12", r"\frac14"))
    a.caption, b.caption = "one half is left", "one quarter is left"
