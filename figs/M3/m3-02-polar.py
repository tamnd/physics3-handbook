"""M3, Chapter 2, fig:lag-polar. A particle at the polar coordinates r and phi, with the two parts of its velocity:
r-dot along the radius and r phi-dot across it."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHI = math.radians(35)
R = 1.6
ALT = ("Axes x and y from an origin O. A line of length r runs from O to a particle, at the angle phi from the x "
       "axis. From the particle two arrows start: r dot along the line, outward, and r phi dot at right angles to "
       "it, in the direction of growing phi.")


@figure("m3-02-polar", size=(0.55 * FULL, 2.3), alt=ALT)
def polar(c):
    c.view(-0.35, 2.45, -0.3, 2.2)
    ph.coord_axes(c, (0, 0), 2.2, labels=("x", "y"))
    o = np.array([0.0, 0.0])
    p = R * np.array([math.cos(PHI), math.sin(PHI)])
    er = p / R
    ep = np.array([-er[1], er[0]])
    c.segment(o, p, color="ink", width=style.VECTOR)
    c.label((o + p) / 2, "r", pos="below right", gap=3)
    c.angle(o, (1, 0), p, r"\phi", r=18)
    c.label(o, "O", pos="below left", gap=3)
    c.arrow(p, p + 0.55 * er, color="accent", width=style.VECTOR, label=r"\dot r", pos="below right")
    c.arrow(p, p + 0.6 * ep, color="accent", width=style.VECTOR, label=r"r\dot\phi", pos="left")
    c.right_angle(p, p + er, p + ep)
    ph.particle(c, p)
