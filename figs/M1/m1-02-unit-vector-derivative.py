"""M1, Chapter 2, fig:unit-vector-derivative (the static state of the moving figure `unit-vector-derivative`).

A body moves counterclockwise on a circle at constant speed. At four places (30, 120, 210 and 300 degrees) the figure
draws r-hat and theta-hat (grey), the velocity v along theta-hat and the acceleration a along -r-hat. All of them turn
with the body; the labels are on the first place only.
"""

import math

import numpy as np

from phb.figlib import HALF, figure

R = 2.0
PLACES = (30, 120, 210, 300)
LU, LV, LA = 0.55, 1.0, 0.8

ALT = ("A circle about a centre, with a body drawn at four places a quarter turn apart. At each place two short grey "
       "arrows point outward and along the circle; a longer arrow v points along the circle, counterclockwise; an "
       "arrow a points to the centre. The arrows turn with the body from place to place.")


@figure("m1-02-unit-vector-derivative", size=(HALF + 0.3, 2.8), alt=ALT)
def unit_derivative(c):
    c.circle((0, 0), R, color="muted", width=0.6)
    c.point((0, 0), None, r=1.2)
    for k, d in enumerate(PLACES):
        t = math.radians(d)
        rh = np.array([math.cos(t), math.sin(t)])
        th = np.array([-math.sin(t), math.cos(t)])
        p = R * rh
        first = k == 0
        c.arrow(p, p + LU * rh, color="muted", width=0.6, label=r"\hat{\mathbf{r}}" if first else None, pos="right")
        c.arrow(p, p + LV * th, color="accent", width=1.1, label=r"\mathbf{v}" if first else None, pos="above")
        c.arrow(p, p + LU * th, color="muted", width=0.6,
                label=r"\hat{\boldsymbol{\theta}}" if first else None, pos="right")
        c.arrow(p, p - LA * rh, color="ink", width=1.1, label=r"\mathbf{a}" if first else None, pos="below")
        c.point(p, None)
    assert abs(np.dot(rh, th)) < 1e-12
