"""M2, Chapter 12, fig:itf-far-geometry. Far from the sources the paths r1 and r2 to the point P are almost parallel,
along the unit vector u = (cos theta, sin theta). Drop the perpendicular from S1 to the path from S2; its foot F
gives the right angle. The piece S2 F = d sin(theta) is the path difference (accent). The angle at S1 between S1 S2
and S1 F is theta again, because the two sides are at right angles to the axis x and to u. Drawn with d = 1.4 and
theta = 28 degrees, in the units of the drawing."""

import math

import numpy as np

from phb.figlib import TEXT_WIDTH, figure, style
from phb.figlib import physics as ph

ALT = ("Two sources S1 and S2 on a vertical line a distance d apart, with the centre O between them. Two long "
       "parallel lines r1 and r2 leave the sources up and to the right at the angle theta from a dashed horizontal "
       "line through O, toward a point P far away. A short line from S1 meets the path from S2 at a right angle. "
       "The piece of the path from S2 below that foot is drawn in red and marked d sin theta. The same angle theta "
       "is marked at S1, between the line of the sources and the short line.")

D, TH = 1.4, math.radians(28)
S1, S2 = np.array([0.0, D / 2]), np.array([0.0, -D / 2])
U = np.array([math.cos(TH), math.sin(TH)])
L = 4.2


@figure("m2-12-far-geometry", size=(0.75 * TEXT_WIDTH, 2.35), alt=ALT)
def far_geometry(c):
    F = S2 + D * math.sin(TH) * U
    assert abs(np.dot(S1 - F, U)) < 1e-12               # the right angle at F
    c.path([(0, 0), (L * math.cos(TH) + 0.2, 0)], color="muted", width=style.CTRL, dash="dashed")
    c.path([(0, 0), 3.2 * U], color="muted", width=style.CTRL, dash="dashed")
    c.angle((0, 0), (1, 0), U, r=26)
    c.label((0, 0), "\\theta", pos=math.degrees(TH) / 2, gap=29)
    c.arrow(S1, S1 + L * U, color="ink", width=style.VECTOR)
    c.path([S2, F], color="accent", width=2.0)
    c.arrow(F, S2 + (L + D * math.sin(TH)) * U, color="ink", width=style.VECTOR)
    c.label(S1 + 0.62 * L * U, "r_1", pos="above left", gap=3)
    c.label(S2 + 0.75 * L * U, "r_2", pos="below right", gap=3)
    c.text(S1 + L * U, "to $P$", pos="right", color="mutedtext")
    c.path([S1, S2], color="muted", width=style.CTRL)
    c.path([S1, F], color="ink", width=style.CTRL)
    c.right_angle(F, S1, S2 + 2 * U)
    c.angle(S1, S2, F, r=13)
    c.label(S1, "\\theta", pos=-90 + math.degrees(TH) / 2, gap=15)
    c.label(0.5 * (S2 + F), "d\\sin\\theta", pos="below right", color="accent", gap=4)
    c.point(S1, "S_1", pos="above left", r=2.4)
    c.point(S2, "S_2", pos="below left", r=2.4)
    c.point((0, 0), r=1.4)
    c.label((0, 0), "O", pos="below left", gap=3)
    ph.dimension(c, S2, S1, "d", offset=0.75)
