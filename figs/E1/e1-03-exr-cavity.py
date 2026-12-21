"""E1, Chapter 3, fig:gau-exr-cavity. The exercise exr:gau-shell-cavity: a neutral metal shell with inner radius
0.10 m and outer radius 0.12 m, cut through its centre O, with a point charge q at 0.05 m from the centre in the hole
and a point P outside at 0.50 m. Drawn to scale; the exercise asks for the charges and the field."""

import math

import numpy as np

from _e1_03 import charge

from phb.figlib import figure, style, tint

RI, RO, XQ, RP = 0.10, 0.12, 0.05, 0.50
assert RI < RO < RP and XQ < RI

ALT = ("The cut through a thick metal spherical shell with centre O. A positive point charge q sits in the hole, off "
       "the centre, halfway to the inner wall. A point P lies outside the shell, on a line from O, at about four "
       "times the outer radius.")


@figure("e1-03-exr-cavity", size=(3.2, 1.5), alt=ALT)
def cav(c):
    t = np.linspace(0, 2 * math.pi, 241)
    ring = np.stack([RO * np.cos(t), RO * np.sin(t)], axis=1)
    hole = np.stack([RI * np.cos(t[::-1]), RI * np.sin(t[::-1])], axis=1)
    c.path(np.vstack([ring, hole]), color=None, closed=True, fill=tint("muted", 0.6), layer=0)
    c.path(ring, color="ink", width=style.VECTOR, closed=True)
    c.path(hole, color="ink", width=style.VECTOR, closed=True)
    c.point((0, 0), label="O", pos="below")
    charge(c, (-XQ * 0.6, XQ * 0.8), 1, r=0.011)
    c.label((-XQ * 0.6, XQ * 0.8), "q", pos="above left", gap=4)
    c.segment((0, 0), (RP, 0), color="muted", width=style.GRID, dash="dashed")
    c.point((RP, 0), label="P", pos="above")
    c.label((RP / 2 + 0.06, 0), r"0.50\ \mathrm{m}", pos="below")
