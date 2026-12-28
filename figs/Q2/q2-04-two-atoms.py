"""Q2, Chapter 4, fig:qho-two-atoms. The two atoms of carbon monoxide on a spring that is longer by x, and one body
of the reduced mass on the same spring at a wall. Of x the carbon atom moves 16/28 and the oxygen atom 12/28, so that
the mass centre (the cross) rests.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import MASS, MU, U  # noqa: E402

SHARE = MASS["O"] / (MASS["C"] + MASS["O"])
assert (f"{SHARE:.2f}", f"{4 / 7:.2f}", f"{MU / U:.2f}") == ("0.57", "0.57", "6.86")
LONG, X, LEFT = 2.4, 0.84, 1.0                                       # rest length, stretch, rest place of C
CENTRE = LEFT + 4 / 7 * LONG
ALT = ("Panel a: a small ball C and a larger ball O with a zigzag spring between them. Dashed circles show where "
       "they rest. C has moved to the left by four sevenths of x, O to the right by three sevenths of x. A cross "
       "on the spring marks the mass centre. Panel b: one ball, mu, on the same spring, whose other end is fixed to "
       "a wall. The ball has moved to the right by x from its dashed circle.")


def spring(c, a, b, y, coils=8, lead=0.15):
    step = (b - a - 2 * lead) / (2 * coils)
    c.path([(a, y), (a + lead, y)] + [(a + lead + (i + 0.5) * step, y + (0.13 if i % 2 else -0.13))
                                      for i in range(2 * coils)] + [(b - lead, y), (b, y)], color="ink",
           width=style.VECTOR)


def ball(c, x, rest, r, name):
    c.circle((rest, 0), r, color="muted", width=style.CTRL, dash="dashed")
    c.circle((x, 0), r, color="ink", width=style.VECTOR, fill="white")
    c.label((x, 0), name, pos="center")


def shift(c, rest, x, name):
    for p in (rest, x):
        c.segment((p, 0.42), (p, 0.72), color="muted", width=style.CTRL)
    c.arrow((rest, 0.6), (x, 0.6), color="accent", width=style.VECTOR)
    c.label(((rest + x) / 2, 0.68), name, pos="above", size="footnotesize")


@figure("q2-04-two-atoms", size=(FULL, 1.6), panels=2, share=True, alt=ALT)
def two_atoms(a, b):
    left, right = LEFT - 4 / 7 * X, LEFT + LONG + 3 / 7 * X
    spring(a, left + 0.27, right - 0.31, 0)
    ball(a, left, LEFT, 0.27, r"\mathrm{C}")
    ball(a, right, LEFT + LONG, 0.31, r"\mathrm{O}")
    shift(a, LEFT, left, r"\tfrac{4}{7}x")
    shift(a, LEFT + LONG, right, r"\tfrac{3}{7}x")
    for s in (-1, 1):
        a.segment((CENTRE - 0.1, -0.1 * s), (CENTRE + 0.1, 0.1 * s), color="accent", width=style.VECTOR)
    b.region([(0.1, -0.6), (0.3, -0.6), (0.3, 0.6), (0.1, 0.6)], color="muted", k=0.5)
    b.segment((0.3, -0.6), (0.3, 0.6), color="ink", width=style.VECTOR)
    rest = 0.3 + LONG
    spring(b, 0.3, rest + X - 0.29, 0)
    ball(b, rest + X, rest, 0.29, r"\mu")
    shift(b, rest, rest + X, "x")
    a.caption, b.caption = "two atoms", "one body"
