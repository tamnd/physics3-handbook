"""E1, Chapter 7, fig:mag-galvanometer. A moving coil galvanometer seen along the axis of the coil.

The poles N (left) and S (right) have faces cut as arcs of a circle of radius R1 about the axis, and a soft iron
cylinder of radius R0 fills the inside of the coil, so in the gap R0 < r < R1 the field is along the radius: inward
on the side of N, outward on the side of S. The two long sides of the coil are in the gap at the angles PHI and
PHI + 180 degrees. The current is out of the page in the side near S and into the page in the side near N, so both
forces I L x B point along the anticlockwise tangent: the torque is the same, N I A B, at every angle PHI. A pointer
fixed to the coil moves over a scale.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph
from _e1_07 import into, outof

R0, R1, RC = 0.82, 1.25, 1.035
PHI = math.radians(25)


def u(a):
    return np.array([math.cos(a), math.sin(a)])


def t(a):
    return np.array([-math.sin(a), math.cos(a)])


# the force on each side, F = I l x B, with z out of the page
zhat = np.array([0, 0, 1.0])
sA, sB = u(PHI), u(PHI + math.pi)
BA = np.r_[sA, 0]           # near S the field points out from the axis
BB = -np.r_[sB, 0]          # near N it points in toward the axis
FA = np.cross(zhat, BA)[:2]
FB = np.cross(-zhat, BB)[:2]
assert np.allclose(FA, t(PHI)) and np.allclose(FB, t(PHI + math.pi))
assert sA[0] * FA[1] - sA[1] * FA[0] > 0 and sB[0] * FB[1] - sB[1] * FB[0] > 0          # both torques anticlockwise

ALT = ("A moving coil meter seen from above. A north pole on the left and a south pole on the right have curved "
       "faces, and an iron cylinder sits between them, so the gap between the poles and the cylinder is a ring. "
       "Short arrows across the gap show the field: from the north pole in toward the cylinder, and out from the "
       "cylinder to the south pole. The coil is a thin rectangle across the cylinder, turned a little anticlockwise. "
       "Its two sides are in the gap, one with the current out of the page and one with the current into the page. "
       "The force on each side points along the gap, so the two forces turn the coil anticlockwise. A pointer on the "
       "coil moves over a curved scale at the top.")


def pole(c, side):
    """The pole on the left (side -1, N) or on the right (side +1, S), with its face an arc of radius R1."""
    a0 = math.radians(140) if side < 0 else math.radians(-40)
    arc = [R1 * u(a0 + k * math.radians(80) / 40) for k in range(41)]
    y = R1 * math.sin(math.radians(40))
    xo = 2.0 * side
    pts = ([(xo, -y)] + arc + [(xo, y)]) if side > 0 else ([(xo, y)] + arc + [(xo, -y)])
    c.polygon(pts, fill=tint("ink", 0.82), color="ink", width=style.VECTOR)
    c.text((1.65 * side, 0), "N" if side < 0 else "S", pos="center")


@figure("e1-07-galvanometer", size=(WIDE * 0.6, 2.9), alt=ALT)
def galvanometer(c):
    pole(c, -1)
    pole(c, 1)
    c.circle((0, 0), R0, color="ink", width=style.VECTOR, fill=tint("ink", 0.9))
    c.text((0, -0.45), "iron", pos="center", size="footnotesize")
    # the radial field in the gap
    for d in (-30, -15, 0, 15, 30):
        a = math.radians(d)
        c.arrow(R0 * u(a) * 1.03, R1 * u(a) * 0.98, color=tint("accent", 0.45), width=style.CTRL)
        c.arrow(R1 * u(a + math.pi) * 0.98, R0 * u(a + math.pi) * 1.03, color=tint("accent", 0.45),
                width=style.CTRL)
    # in the gap below the lowest arrow on the right, clear of the face of the pole
    c.label(RC * u(math.radians(-43)), r"\mathbf{B}", pos="center", color="accent")
    # the coil: its top side crosses over the cylinder, its two long sides are in the gap
    w = 0.05 * t(PHI)
    c.polygon([RC * sA + w, RC * sB + w, RC * sB - w, RC * sA - w], color="ink", width=1.2)
    outof(c, RC * sA, r=0.085, color="ink")
    into(c, RC * sB, r=0.085, color="ink")
    ph.force(c, RC * sA + 0.1 * FA, 0.5 * FA, r"\mathbf{F}", pos="right")
    ph.force(c, RC * sB + 0.1 * FB, 0.5 * FB, r"\mathbf{F}", pos="left")
    # the pointer and the scale
    ap = PHI + math.radians(90)
    c.segment(0.3 * u(ap), 1.95 * u(ap), color="ink", width=1.0)
    c.arc((0, 0), 1.85, 55, 125, color="ink", width=style.CTRL)
    for k in range(8):
        a = math.radians(55 + 10 * k)
        c.segment(1.85 * u(a), 1.95 * u(a), color="ink", width=style.CTRL)
