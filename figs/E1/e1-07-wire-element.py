"""E1, Chapter 7, fig:mag-wire-element. A straight wire at the angle theta to a uniform B.

B = B x (to the right). The current runs along u = (cos theta, -sin theta), down to the right, with theta = 35
degrees. u x B = (cos, -sin, 0) x (1, 0, 0) = (0, 0, sin theta): out of the page. Each element dl feels
I dl x B, out of the page, and all are equal.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from _e1_07 import outof

TH = math.radians(35)
U = np.array([math.cos(TH), -math.sin(TH)])
assert np.cross([U[0], U[1], 0], [1.0, 0, 0])[2] > 0

ALT = ("Horizontal arrows of a uniform field B point to the right. A straight wire crosses them, going down to the "
       "right at the angle theta below the direction of B, with the current I. One short piece of the wire, d l, "
       "is drawn as a thick arrow. At several points along the wire a dot in a circle shows that the force on each "
       "piece points out of the page.")


@figure("e1-07-wire-element", size=(WIDE * 0.8, 2.0), alt=ALT)
def element(c):
    for y in (-1.2, -0.6, 0.0, 0.6, 1.2):
        c.arrow((-2.0, y), (2.0, y), color="accent", width=style.CTRL)
    c.label((2.0, 1.2), r"\mathbf{B}", pos="right", color="accent")
    a, b = -1.9 * U, 1.9 * U
    c.segment(a, b, color="ink", width=1.6)
    c.arrow(0.6 * U + 0.22 * np.array([U[1], -U[0]]) * -1, 1.1 * U + 0.22 * np.array([U[1], -U[0]]) * -1,
            color="ink", width=style.VECTOR, label="I", pos="above right")
    c.arrow(-0.25 * U, 0.25 * U, color="ink", width=2.2)
    c.label(0.0 * U, r"\mathrm{d}\boldsymbol{\ell}", pos="below left")
    q = 0.4 * np.array([-U[1], U[0]])
    outof(c, q, r=0.09, color="ink")
    c.label(q + (0.05, 0.05), r"\mathrm{d}\mathbf{F}", pos="above right")
    c.text(q + (0.15, -0.05), "out of the page", pos="right", size="small")
    c.angle((0, 0), U, (1, 0), label=r"\theta", r=22)
