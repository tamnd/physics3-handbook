"""B1, Chapter 5, fig:bik-exr-rider-lean, problem exr:bik-rider-lean. A bicycle and its rider in a turn to the left,
from behind. The bicycle leans by phi_b (drawn at 32 degrees) with its centre of mass at h_b from the contact line;
the line from the contact line to the centre of mass of the rider leans by phi_r (drawn at 14 degrees), at h_r. The
lengths are those of the problem, 0.55 m and 1.20 m; the body of the rider is a sketch."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import rot

PB, PR = 32.0, 14.0
HB, HR = 0.55, 1.20
UB, UR = rot((0, 1), PB), rot((0, 1), PR)
NB = rot((1, 0), PB)
CB, CR = HB * UB, HR * UR
SADDLE = 0.92 * UB
assert PR < PB

ALT = ("A bicycle and its rider seen from behind, on a hatched ground. The bicycle leans far to the left; the body "
       "of the rider is more upright. Two dashed lines start at the contact point: one along the bicycle "
       "to its centre of mass, labelled h b, at the angle phi b from a dashed vertical line, and one to the centre "
       "of mass of the rider, labelled h r, at the smaller angle phi r. Thin lines join the names phi b and phi r, "
       "on the right, to their angles.")


def bp(x, y):
    return x * NB + y * UB


@figure("b1-05-exr-rider-lean", size=(2.6, 2.6), alt=ALT)
def exr_rider_lean(c):
    ph.ground(c, -1.05, 0.45, 0.0)
    c.path([bp(-0.022, 0), bp(0.022, 0), bp(0.022, 0.66), bp(-0.022, 0.66)], color="muted", closed=True,
           fill="white", width=0.8)
    c.path([bp(0, 0.66), bp(0, 0.9)], color="muted", width=1.2)
    c.path([bp(-0.24, 1.07), bp(0.24, 1.07)], color="muted", width=1.2)
    hip, shoulder = CR - 0.22 * UR, CR + 0.3 * UR
    c.path([hip, shoulder], color="muted", width=5.0)
    c.circle(CR + 0.41 * UR, 0.09, color="muted", fill="white", width=0.8)
    for k in (-1, 1):
        pedal = bp(0.12 * k, 0.42)
        c.path([hip, (hip + pedal) / 2 + 0.08 * k * NB, pedal], color="muted", width=1.0)
        c.path([shoulder, bp(0.22 * k, 1.07)], color="muted", width=1.0)
    c.helper((0, 0), (0, 1.45))
    c.segment((0, 0), CB, color="ink", width=0.8, dash="dashed")
    c.segment((0, 0), CR, color="ink", width=0.8, dash="dashed")
    ph.cm_mark(c, CB, r=0.045)
    ph.cm_mark(c, CR, r=0.045)
    c.label(0.5 * CB, r"h_\mathrm{b}", pos="below left")
    c.label(0.75 * CR, r"h_\mathrm{r}", pos="right")
    c.angle((0, 0), (0, 1), UR, r=44)
    c.angle((0, 0), (0, 1), UB, r=24)
    # the middles of the arcs of 44 pt and 24 pt, about 0.39 m and 0.21 m from the contact
    for ang, r, at, name in ((PR / 2, 0.39, (0.3, 0.6), "r"), (PB / 2, 0.21, (0.3, 0.3), "b")):
        c.segment(r * rot((0, 1), ang), at, color="muted", width=0.5)
        c.label(at, rf"\phi_\mathrm{{{name}}}", pos="right")
    c.point((0, 0), r=2.0)
    c.view(-1.1, 0.55, -0.2, 1.8)
