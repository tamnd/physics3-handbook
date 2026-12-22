"""B1, Chapter 5, fig:bik-geometry, Section 3 (steering geometry). The front of a bicycle from the side, the front
to the right: the steering axis at the head angle theta to the ground, the fork offset d from the axle to the axis,
the trail c along the ground from the contact point to the place where the axis meets the ground, and the normal
trail c_n from the contact point to the axis. Drawn with r = 0.34 m, theta = 66 degrees and d = 45 mm, so that
c = (r cos(theta) - d) / sin(theta) (eq:bik-trail) is large enough to be seen. The asserts check that the ground
point and the foot of the normal trail lie on the axis."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

R, TH, D = 0.34, math.radians(66.0), 0.045
U = np.array([-math.cos(TH), math.sin(TH)])          # along the axis, up and back
N = np.array([math.sin(TH), math.cos(TH)])           # at right angles to it, forward
AX = np.array([0.0, R])
FOOT = AX - D * N                                    # the point of the axis nearest the axle
CT = (R * math.cos(TH) - D) / math.sin(TH)
CN = R * math.cos(TH) - D
G = np.array([CT, 0.0])
Q = CN * N                                           # the foot of the normal trail on the axis
for p in (G, Q):
    v = p - FOOT
    assert abs(v[0] * U[1] - v[1] * U[0]) < 1e-12
assert abs(CN - CT * math.sin(TH)) < 1e-12 and CT > 0

ALT = ("The front wheel of a bicycle from the side, with the front to the right, standing on a hatched ground. A "
       "dashed straight line, the steering axis, runs up and back through the head of the frame and meets the "
       "ground a little ahead of the contact point of the wheel, at the angle theta behind it. The fork comes down "
       "along the axis and bends forward to the axle; the short distance d runs from the axis to the axle. Below "
       "the ground, the distance c runs from the contact point to the place where the axis meets the ground. A "
       "short line runs from the contact point to the axis, at right angles to it; a thin line joins it to the name c "
       "n on the right.")


@figure("b1-05-geometry", size=(3.3, 3.3), alt=ALT)
def geometry(c):
    ph.ground(c, -0.45, 0.45, 0.0)
    c.circle(AX, R, color="ink", width=1.4)
    c.circle(AX, R - 0.03, color="muted", width=0.6)
    s0, s1 = 0.66 / math.sin(TH), 0.8 / math.sin(TH)
    c.segment(G - 0.06 * U, G + 0.92 * U, color="muted", width=0.8, dash="dashed")
    c.segment(G + s0 * U, G + s1 * U, color="ink", width=3.0)
    c.path([G + s0 * U, FOOT + 0.14 * U, AX], color="ink", width=1.6, smooth=True)
    top = G + s1 * U
    c.path([top, top + (-0.45, 0.02)], color="ink", width=1.6)
    c.path([G + s0 * U, G + s0 * U + (-0.45, -0.28)], color="ink", width=1.6)
    c.path([top, top + 0.05 * U + (0.07, 0.0)], color="ink", width=1.6)
    c.point(AX, r=2.0)
    c.point((0, 0), r=2.0)
    c.angle(G, G + U, G + (-1, 0), label=r"\theta", r=34)
    ph.dimension(c, FOOT, AX, "d", offset=-0.1)
    ph.dimension(c, (0, 0), G, "c", offset=-0.17)
    c.segment((0, 0), Q, color="muted", width=0.8)
    c.segment(Q / 2, (0.28, 0.05), color="muted", width=0.5)
    c.label((0.28, 0.05), r"c_\mathrm{n}", pos="right")
    c.view(-0.45, 0.45, -0.25, 0.85)
