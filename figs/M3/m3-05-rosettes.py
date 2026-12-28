"""M3, Chapter 5, fig:orb-rosettes. Orbits of four power forces -k r^n, each from the near point r1 = 1 out to the
far point r2 = 3, from the orbit equation. (a) n = 1, a spring: an ellipse about the centre. (b) n = -2, gravity:
an ellipse with the centre at a focus. (c) n = -1: the near point turns back by 360 - 2(124.3) = 111.4 degrees in
each turn. (d) n = -2.5: the angle from near to far point is 259.9 degrees, and the near point moves forward."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import FULL, figure, style

# the number of arcs from one turning point to the next; an odd number ends the path at a far point
CASES = [(1, 4, "(a)"), (-2, 2, "(b)"), (-1, 15, "(c)"), (-2.5, 7, "(d)")]
PSI = {n: math.degrees(k.psi(n, 1.0, 3.0)) for n, _, _ in CASES}
assert abs(PSI[1] - 90) < 1e-3 and abs(PSI[-2] - 180) < 1e-3
assert round(PSI[-1], 1) == 124.3 and round(PSI[-2.5], 1) == 259.9
ALT = ("Four panels, each with a dot at the centre and an orbit between two dashed circles of radius 1 and 3. (a) An "
       "ellipse centred on the dot. (b) An ellipse with the dot near one end. (c) A rosette: loops between the two "
       "circles whose far points move round backwards. (d) A rosette whose far points move round forwards, with wide "
       "loops.")


@figure("m3-05-rosettes", size=(FULL, 1.6), panels=4, alt=ALT)
def rosettes(*cs):
    for c, (n, arcs, _) in zip(cs, CASES):
        turns = arcs * PSI[n] / 360
        c.circle((0, 0), 1.0, color="muted", width=style.CONSTR, dash="dashed")
        c.circle((0, 0), 3.0, color="muted", width=style.CONSTR, dash="dashed")
        pts = k.rosette(n, 1.0, 3.0, turns, steps=720)
        c.path(pts, color="accent", width=style.CTRL)
        c.point((0, 0), color="ink", r=2.2)
        c.caption = f"$n = {n}$"
