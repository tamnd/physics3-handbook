"""E3, Chapter 10, fig:dif-exr-oblique. A plane wave meets a slit at an angle: the sketch of exr:dif-oblique.

Seen edge on, not to scale. An opaque screen stands upright (x from 0 to 0.12), with a gap of width a = 1.2 drawing
units between y = -0.6 and y = 0.6 (the dimension "a" is drawn inside the gap). A plane wave comes from the lower
left, its direction at theta_i = 30 degrees to the normal of the screen: three straight wavefronts at right angles to
it, the front one touching the lower edge of the gap, and a ray with an arrow toward the lower edge. The normal there
is dashed, and the arc marks theta_i between the normal and the ray. The front wavefront reaches the upper edge only
after it has gone a further a sin(theta_i) = 0.6 units along the ray: this extra path is the short bold segment from
the wavefront to the upper edge. On the right, two parallel rays leave the two edges at theta = 20 degrees above the
normal (dashed at the upper edge, with the arc theta). No numbers are printed.
"""

import math

import numpy as np

from _e3_10b import W, ray
from phb.figlib import figure, style

T = 0.12                    # the thickness of the screen
HA = 0.6                    # half the width of the gap
HS = 1.45                   # the screen runs from -HS to HS
TI, TO = 30.0, 20.0         # theta_i and theta, degrees
K = np.array([math.cos(math.radians(TI)), math.sin(math.radians(TI))])      # the direction of the wave
E = np.array([-K[1], K[0]])                                                 # along a wavefront
LO, UP = np.array([0.0, -HA]), np.array([0.0, HA])
FOOT = LO + float(np.dot(UP - LO, E)) * E   # the point of the front wavefront nearest the upper edge
assert abs(float(np.linalg.norm(UP - FOOT)) - 2 * HA * math.sin(math.radians(TI))) < 1e-12
assert abs(float(np.dot(UP - FOOT, E))) < 1e-12

ALT = ("A sketch of an upright opaque screen with a gap of width a. From the lower left, straight parallel "
       "wavefronts approach the screen at a slant, with a ray at the angle theta i to the dashed normal of the screen. "
       "The front wavefront touches the lower edge of the gap first; a short bold segment marks the extra distance "
       "it must go to reach the upper edge. On the right, parallel rays leave both edges at the angle theta to the "
       "normal.")


def front(c, s):
    """The wavefront a distance s behind the front one, cut to the left of the screen and to the drawing."""
    p = LO - s * K
    ts = np.linspace(0.0 if s == 0 else -4.0, 4.0, 801)
    pts = [p + t * E for t in ts]
    pts = [q for q in pts if (s == 0 or q[0] <= -0.06) and abs(q[1]) <= HS]
    c.path([tuple(pts[0]), tuple(pts[-1])], color="accent", width=style.CTRL)


@figure("e3-10-exr-oblique", size=(W(0.75), 2.2), alt=ALT)
def exr_oblique(c):
    for y0, y1 in ((HA, HS), (-HS, -HA)):
        c.region([(0.0, y0), (T, y0), (T, y1), (0.0, y1)], color="muted", k=0.6, edge="ink", width=style.CTRL)
    for s in (0.0, 0.55, 1.1):
        front(c, s)
    c.segment(tuple(FOOT), tuple(UP), color="ink", width=style.VECTOR * 1.8)
    ray(c, LO - 1.45 * K, LO, color="accent", width=style.CURVE, at=0.5)
    c.segment(tuple(LO), (-1.15, -HA), color="ink", width=style.CONSTR, dash="dashed")
    c.arc(tuple(LO), 0.6, 180.0, 180.0 + TI, color="ink", width=style.CTRL)
    m = LO + 0.62 * np.array([math.cos(math.radians(180 + TI / 2)), math.sin(math.radians(180 + TI / 2))])
    c.label(tuple(m), r"\theta_\mathrm{i}", pos="left", gap=2)
    out = np.array([math.cos(math.radians(TO)), math.sin(math.radians(TO))])
    for p in ((T, HA), (T, -HA)):
        ray(c, np.array(p), np.array(p) + 1.55 * out, color="accent", width=style.CURVE, at=0.6)
    c.segment((T, HA), (T + 1.4, HA), color="ink", width=style.CONSTR, dash="dashed")
    c.arc((T, HA), 0.95, 0.0, TO, color="ink", width=style.CTRL)
    q = np.array([T, HA]) + 0.97 * np.array([math.cos(math.radians(TO / 2)), math.sin(math.radians(TO / 2))])
    c.label(tuple(q), r"\theta", pos="right", gap=2)
    c.segment((0.5 * T, HA), (0.5 * T, -HA), color="ink", width=style.CONSTR, arrow="<->")
    c.label((T, 0.0), "a", pos="right", gap=3)
