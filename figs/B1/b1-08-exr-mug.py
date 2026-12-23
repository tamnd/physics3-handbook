"""B1, Chapter 8, fig:srf-exr-mug, exr:srf-spin-down. A mug of radius R = 5.0 cm, cut through its axis, with coffee
of mean depth H = 8.0 cm that turns at the angular speed Omega = 9.42 rad/s (one and a half turns each second). The
surface dips at the centre by Delta z = 11.3 mm (eq:srf-dip), drawn 2 cm deep, and a slow layer of thickness
delta = 0.326 mm (eq:srf-layer), drawn 0.7 cm thick, lies on the bottom. Units cm."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import G

ALT = ("A mug cut through its middle, with a dashed vertical axis and a handle on the right. The shaded coffee has "
       "a surface that dips in the middle. A curved arrow round the axis above the coffee is labelled Ω. A double "
       "arrow near the axis between the lowest point of the surface and a dotted line at the level of the wall "
       "is labelled Δz. A double arrow along the left wall from the bottom to the mean level of the surface is "
       "labelled H, and a double arrow under the mug from the axis to the wall is labelled R. A darker layer on "
       "the bottom is marked δ by a double arrow outside the right wall.")

R, H = 5.0, 8.0                       # cm
OMEGA = 2 * math.pi * 1.5
assert round(OMEGA, 2) == 9.42
assert round(OMEGA ** 2 * (R / 100) ** 2 / (2 * G) * 1000, 1) == 11.3
assert round((1.00e-6 / OMEGA) ** 0.5 * 1000, 3) == 0.326
DIP, DL = 2.0, 0.7                    # as drawn, not to scale
WALL = 10.0


def surf(r):
    return H - DIP / 2 + DIP * (r / R) ** 2


@figure("b1-08-exr-mug", size=(3.4, 2.9), alt=ALT)
def exr_mug(c):
    top = [(-R + 2 * R * k / 80, surf(-R + 2 * R * k / 80)) for k in range(81)]
    c.region([(-R, 0), (R, 0)] + top[::-1], color="accent", k=0.85)
    c.region([(-R, 0), (R, 0), (R, DL), (-R, DL)], color="accent", k=0.65)
    c.segment((-R, DL), (R, DL), color="accent", width=0.5, dash="dashed")
    c.curve(top, color="accent", width=1.0)
    c.path([(-R, WALL), (-R, 0), (R, 0), (R, WALL)], color="ink", width=1.6)
    c.path([(R + 1.5 * math.cos(math.radians(a)), 5.7 + 2.3 * math.sin(math.radians(a))) for a in range(90, -91, -6)],
           color="ink", width=1.6)
    c.segment((0, -0.4), (0, WALL + 1.6), color="muted", width=0.5, dash="dashed")
    ell = [(1.4 * math.cos(math.radians(a)), WALL + 0.9 + 0.35 * math.sin(math.radians(a)))
           for a in range(200, 521, 8)]
    c.path(ell, color="ink", width=0.9, arrow="->")
    c.label((1.4, WALL + 0.9), r"\Omega", pos="right")
    c.segment((0, surf(R)), (R, surf(R)), color="muted", width=0.6, dash="dotted")
    ph.dimension(c, (0.4, surf(0.4)), (0.4, surf(R)), None, ext=False)
    c.label((0.4, (surf(0) + surf(R)) / 2), r"\Delta z", pos="right")
    c.segment((-R, H), (-R - 1.0, H), color="muted", width=0.4)
    ph.dimension(c, (-R - 0.7, 0), (-R - 0.7, H), "H", ext=False)
    c.segment((0, -0.4), (0, -1.3), color="muted", width=0.4)
    c.segment((R, -0.1), (R, -1.3), color="muted", width=0.4)
    ph.dimension(c, (R, -1.0), (0, -1.0), "R", ext=False)
    ph.dimension(c, (R + 0.55, 0), (R + 0.55, DL), None, ext=False)
    c.segment((R, DL), (R + 0.75, DL), color="muted", width=0.4)
    c.label((R + 0.55, DL / 2), r"\delta", pos="right")
    c.view(-R - 1.6, R + 2.0, -1.9, WALL + 1.5)
