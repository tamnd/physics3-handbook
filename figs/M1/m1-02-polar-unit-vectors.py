"""M1, Chapter 2, fig:polar-unit-vectors.

A point P at r = 3 and theta = 35 degrees, with the position vector r, the angle theta, and the unit vectors r-hat and
theta-hat at P (length 1, perpendicular). The fixed unit vectors x-hat and y-hat are drawn at the origin. A dotted arc
of radius r shows that theta-hat is tangent to the circle through P.
"""

import math

import numpy as np

from phb.figlib import HALF, figure

R, TH = 3.0, math.radians(35)
RH = np.array([math.cos(TH), math.sin(TH)])
TH_HAT = np.array([-math.sin(TH), math.cos(TH)])
assert abs(RH @ TH_HAT) < 1e-12

ALT = ("Axes x and y meet at the origin O, where two short arrows show the unit vectors x-hat and y-hat. An arrow r "
       "runs from O to a point P up and to the right, at the angle theta from the x axis. At P a short arrow r-hat "
       "points straight away from O, and a second short arrow theta-hat points at right angles to it, along a "
       "dotted circle about O.")


@figure("m1-02-polar-unit-vectors", size=(HALF, 2.3), alt=ALT)
def polar_unit(c):
    o = np.array([0.0, 0.0])
    c.arrow((-0.3, 0), (4.4, 0), color="muted", width=0.5, label="x", pos="below")
    c.arrow((0, -0.3), (0, 3.6), color="muted", width=0.5, label="y", pos="left")
    c.label(o, "O", pos="below left")
    a = np.radians(np.linspace(5, 85, 60))
    c.curve([R * np.array([math.cos(t), math.sin(t)]) for t in a], color="muted", width=0.4, dash="dotted")
    p = R * RH
    c.arrow(o, p, color="ink", width=0.9, label=r"\mathbf{r}", pos="above left", at=0.55)
    c.angle(o, (1, 0), p, label=r"\theta", r=16)
    c.arrow(o, o + 0.8 * np.array([1.0, 0.0]), color="muted", width=0.9, label=r"\hat{\mathbf{x}}", pos="above")
    c.arrow(o, o + 0.8 * np.array([0.0, 1.0]), color="muted", width=0.9, label=r"\hat{\mathbf{y}}", pos="right")
    c.arrow(p, p + RH, color="accent", width=1.1, label=r"\hat{\mathbf{r}}", pos="right")
    c.arrow(p, p + TH_HAT, color="accent", width=1.1, label=r"\hat{\boldsymbol{\theta}}", pos="above")
    c.right_angle(p, p + RH, p + TH_HAT)
    c.point(p, "P", pos="below right")
