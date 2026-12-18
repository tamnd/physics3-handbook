"""E1, Chapter 2, fig:efl-line-density. The density of lines measures E. The same 16 lines of a charge q cross the
circle of radius r and the circle of radius 2r. In space the sphere of radius 2r has 4 times the area, so the number
of lines per unit area falls by 4, as E = kq/r^2 does. A patch of area A at r and the patch of area 4A at 2r that the
same cone of lines crosses are marked."""

import math

import numpy as np

from _e1_02 import charge

from phb.figlib import WIDE, figure

ALT = ("Sixteen straight lines go out from a positive charge. Two circles about the charge, of radius r and 2r, cut "
       "the lines. A short thick arc on the inner circle, marked A, and an arc twice as long on the outer circle, "
       "marked 4A, are crossed by the same two lines.")


@figure("e1-02-line-density", size=(WIDE, 2.5), alt=ALT)
def density(c):
    c.view(-3.3, 3.3, -2.6, 2.6)
    n = 16
    for k in range(n):
        t = 2 * math.pi * k / n
        d = np.array([math.cos(t), math.sin(t)])
        c.segment(0.2 * d, 3.2 * d, color="ink", width=0.6)
        c.arrow(2.6 * d, 2.75 * d, width=0.6)
    c.circle((0, 0), 1.0, color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), 2.0, color="muted", width=0.5, dash="dashed")
    a0, a1 = 0.0, 360.0 / n
    c.arc((0, 0), 1.0, a0, a1, color="accent", width=2.0)
    c.arc((0, 0), 2.0, a0, a1, color="accent", width=2.0)
    m = math.radians((a0 + a1) / 2)
    c.label((1.0 * math.cos(m), 1.0 * math.sin(m)), "A", pos="right", gap=3)
    c.label((2.0 * math.cos(m), 2.0 * math.sin(m)), "4A", pos="right", gap=3)
    t1, t2 = math.radians(236.25), math.radians(281.25)
    c.arrow((0, 0), (math.cos(t1), math.sin(t1)), color="muted", width=0.5)
    c.arrow((0, 0), (2 * math.cos(t2), 2 * math.sin(t2)), color="muted", width=0.5)
    c.label((0.62 * math.cos(t1), 0.62 * math.sin(t1)), "r", pos="right", gap=2, halo=True)
    c.label((1.6 * math.cos(t2), 1.6 * math.sin(t2)), "2r", pos="right", gap=2, halo=True)
    charge(c, (0, 0), 1, r=0.18, label="q", pos="above left")
