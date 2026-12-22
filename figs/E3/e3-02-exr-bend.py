"""E3, Chapter 2, fig:rfr-exr-bend (exr:rfr-bent-jet). A rod of radius a = 0.6 bent about O with its axis at R = 2.2.
A ray parallel to the axis at r0 = 2.0 from O meets the outer surface (radius R + a) at theta with
sin(theta) = r0/(R + a), here 45.6 degrees (asserted), measured from the normal through O.
"""

import math

import numpy as np

from _e3_02 import W, mark, ray, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

A, R, R0 = 0.6, 2.2, 2.0
RO, RI = R + A, R - A
H = np.array([math.sqrt(RO**2 - R0**2), R0])
TH = math.degrees(math.asin(R0 / RO))
assert abs(math.degrees(math.acos(np.dot(H / RO, (1.0, 0.0)))) - TH) < 1e-9 and round(TH, 1) == 45.6
END = 12.0
XL = -1.7
NO = H / RO
OUTR = np.array([1.0, 0.0]) - 2 * NO[0] * NO

ALT = ("A rod bent into an arc about a centre O. On the left the rod is straight and horizontal; from the vertical "
       "line above O it curves down to the right around O. Its axis, dashed, has the radius R about O, and the rod "
       "has the radius a. A ray runs to the right parallel to the axis, at the height r 0 above O, crosses into the "
       "bend, and meets the outer surface. The normal there, dashed, points to O, and the angle theta between the ray "
       "and the normal is marked. The ray is reflected down.")


@figure("e3-02-exr-bend", size=(W(0.6), 2.1), alt=ALT)
def bend(c):
    c.view(-1.9, 3.1, -0.35, 3.05)
    angs = np.linspace(90.0, END, 60)
    outer = [RO * unit(t) for t in angs]
    inner = [RI * unit(t) for t in angs[::-1]]
    c.region([(XL, RO)] + outer + inner + [(XL, RI)], color="accent", k=0.85)
    c.polyline([(XL, RO)] + outer, color="ink", width=style.VECTOR)
    c.polyline([(XL, RI)] + [RI * unit(t) for t in angs], color="ink", width=style.VECTOR)
    c.polyline([(XL, R)] + [R * unit(t) for t in angs], color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0.0, 0.0), (0.0, RO + 0.15), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((0.0, 0.0), H + 0.3 * NO, color="muted", width=style.CTRL, dash="dashed")
    ray(c, (XL, R0), H, width=style.VECTOR, at=0.15)
    ray(c, H, H + 0.6 * OUTR, width=style.VECTOR)
    mark(c, H, (0.0, 0.0), (XL, R0), r"\theta", r=24)
    c.point((0.0, 0.0), "O", pos="below")
    ph.dimension(c, (0.0, 0.0), (0.0, R0), "r_0", offset=0.3)
    ph.dimension(c, (0.0, 0.0), R * unit(25.0), "R", offset=0.0)
    ph.dimension(c, R * unit(25.0), RO * unit(25.0), "a", offset=0.0)
