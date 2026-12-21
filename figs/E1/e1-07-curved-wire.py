"""E1, Chapter 7, fig:mag-curved-wire. A curved wire and a straight wire from a to b in a uniform B.

B = B z (out of the page). The force on a piece dl = (dx, dy) is I dl x B = I B (dy, -dx): the direction of the
piece turned a right angle with the clock. The pieces of the curved wire get forces in many directions; their sum
is I l_ab x B = I B (0, -|ab|): down the page for a to b along x.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from _e1_07 import dots

A, B = np.array([-1.5, 0.0]), np.array([1.5, 0.0])


def wiggle(s):
    """The curved wire, s from 0 to 1."""
    x = -1.5 + 3 * s
    return np.array([x, 1.1 * math.sin(math.pi * s) + 0.35 * math.sin(3 * math.pi * s)])


S = np.linspace(0, 1, 200)
PTS = np.array([wiggle(s) for s in S])
total = np.sum([np.cross(np.r_[PTS[k + 1] - PTS[k], 0], [0, 0, 1.0])[:2] for k in range(len(PTS) - 1)], axis=0)
assert np.allclose(total, [0.0, -3.0])          # I l_ab x B, with I = B = 1

ALT = ("A field B out of the page, shown by dots. A curved wire with bumps and a straight wire both go from the "
       "point a on the left to the point b on the right, with the current I. Short arrows on the curved wire show "
       "the forces on its small pieces, each at a right angle to the wire, in many directions. Below the straight "
       "wire one arrow shows the force I l_ab cross B, which points down the page; it is the sum of the small "
       "forces.")


@figure("e1-07-curved-wire", size=(WIDE * 0.8, 2.2), alt=ALT)
def curved(c):
    dots(c, -2.0, 2.0, -1.5, 1.5, step=0.5, r=0.9,
         skip=lambda x, y: min(np.hypot(*(PTS - (x, y)).T)) < 0.2 or abs(y) < 0.15 and abs(x) < 1.6
         or 0.0 < x < 1.3 and -1.25 < y < -0.75)
    c.curve(PTS, color="ink", width=1.4)
    c.segment(A, B, color="ink", width=1.4)
    c.arrow(wiggle(0.12), wiggle(0.17), color="ink", width=style.VECTOR, label="I", pos="left")
    c.arrow((-0.2, 0), (0.2, 0), color="ink", width=style.VECTOR, label="I", pos="above")
    for s in (0.08, 0.25, 0.42, 0.58, 0.75, 0.92):
        p = wiggle(s)
        d = wiggle(s + 1e-3) - wiggle(s - 1e-3)
        d = d / np.linalg.norm(d)
        f = np.array([d[1], -d[0]])
        c.arrow(p + 0.05 * f, p + 0.4 * f, color="accent", width=style.VECTOR)
    c.point(A, "a", pos="left", r=2.0)
    c.point(B, "b", pos="right", r=2.0)
    c.arrow((0, -0.1), (0, -1.0), color="accent", width=1.3,
            label=r"I\boldsymbol{\ell}_{ab}\times\mathbf{B}", pos="right")
    c.label((2.0, 1.5), r"\mathbf{B}", pos="right", color="accent")
