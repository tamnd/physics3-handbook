"""B1, Chapter 5, fig:bik-exr-tyre, problem exr:bik-wide-tyre. A wheel with a round tyre from behind, leaning to the
left by phi_w. The cross section of the tyre has the radius rho and the centre C, in the plane of the wheel; the
contact point T is right below C, to the inner side of the plane. The centre of mass is at h - rho from C along the
plane (h is its height when upright), and the line from T to it leans by phi. Drawn with h = 1.0, rho = 0.15 and
phi_w = 35 degrees, a tyre much larger than a real one. The assert checks the relation of part (a)."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import rot

HH, RHO, PW = 1.0, 0.15, 35.0
UW = rot((0, 1), PW)
C = np.array([0.0, RHO])
CM = C + (HH - RHO) * UW
E = C - RHO / math.cos(math.radians(PW)) * UW        # where the plane of the wheel meets the ground
PHI = math.degrees(math.atan2(-CM[0], CM[1]))
assert abs(E[1]) < 1e-12 and E[0] > 0
assert abs(math.sin(math.radians(PW - PHI)) - RHO * math.sin(math.radians(PHI)) / (HH - RHO)) < 1e-12

ALT = ("A wheel seen from behind, leaning to the left, on a hatched ground. At its bottom the tyre is a circle with "
       "the centre C and the radius rho, which touches the ground at the point T right below C. A dashed line, the "
       "plane of the wheel, runs from the ground a little to the right of T up through C to past the centre of "
       "mass; it makes the angle phi w with a dashed vertical line. A second line runs from T to the centre of "
       "mass and makes the smaller angle phi with a dashed vertical line through T. Thin lines join the name T, on "
       "the right, to its point and the name phi w, on the right, to its angle.")


@figure("b1-05-exr-tyre", size=(2.6, 2.6), alt=ALT)
def exr_tyre(c):
    ph.ground(c, -0.75, 0.45, 0.0)
    c.segment(C, C + 0.62 * UW, color="muted", width=4.0)
    c.circle(C, RHO, color="ink", fill="white", width=1.0)
    c.segment(E, CM + 0.12 * UW, color="ink", width=0.8, dash="dashed")
    c.segment((0, 0), CM, color="ink", width=0.9)
    ph.cm_mark(c, CM, r=0.04)
    c.segment(C, (0, 0), color="ink", width=0.6)
    RAD = C + RHO * np.array([math.cos(math.radians(-30)), math.sin(math.radians(-30))])
    c.segment(C, RAD, color="ink", width=0.6)
    c.label(RAD, r"\rho", pos="right")                  # outside the tyre, clear of the dashed lines
    c.point(C, "C", pos="above right", r=1.8)
    c.point((0, 0), None, r=2.0)
    c.segment((0.012, 0.004), (0.235, 0.04), color="muted", width=0.5)   # stays below the tyre and clear of the hatching
    c.label((0.235, 0.04), "T", pos="right")
    c.helper((0, 0), (0, 1.0))
    c.helper(E, E + (0, 0.62))
    c.angle((0, 0), (0, 1), CM, label=r"\phi", r=108)
    c.angle(E, E + (0, 1), E + UW, r=60)
    mid = E + 0.42 * rot((0, 1), PW / 2)                # the middle of the arc of 60 pt, about 0.42 m
    c.segment(mid, (0.25, 0.55), color="muted", width=0.5)
    c.label((0.25, 0.55), r"\phi_\mathrm{w}", pos="right")
    c.view(-0.8, 0.5, -0.2, 1.15)
