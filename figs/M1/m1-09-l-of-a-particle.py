"""M1, Chapter 9, fig:l-of-a-particle. The angular momentum L = r x p of a particle: (a) the parallelogram of r and
p, of area |L|, and the lever arm r_perp of p about O; (b) the same vectors in space, with L at right angles to both.
The program checks that the area of the parallelogram is r_perp p."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib.space import Camera

R = np.array([2.2, 0.7])
PV = np.array([0.5, 1.3])
U = PV / np.linalg.norm(PV)
FOOT = R - (R @ U) * U                # the foot of the perpendicular from O to the line of p
RP = np.linalg.norm(FOOT)
assert abs(abs(R[0] * PV[1] - R[1] * PV[0]) - RP * np.linalg.norm(PV)) < 1e-12

ALT = ("Two panels. Left, in the plane: an arrow r from the point O to a particle, and an arrow p from the "
       "particle. A shaded parallelogram is built on r and p. The line of p is extended as a dashed line back past "
       "the particle, and a short segment from O meets it at a right angle; it is the lever arm r perp. The angle "
       "phi is marked between r and p. Right, in space: the same r and p lie in a tinted plane, and an arrow L "
       "stands up from O at right angles to the plane.")


@figure("m1-09-l-of-a-particle", size=(4.7, 2.4), panels=2, ratios=(1.1, 1), share=False, alt=ALT)
def lpart(a, b):
    o = np.zeros(2)
    a.region([o, R, R + PV, PV], color="accent", k=0.85)
    a.helper(o, PV)
    a.helper(PV, R + PV)
    a.segment(R - 2.0 * U, R + 1.6 * U, color="muted", width=style.CONSTR, dash="dashed")
    a.segment(o, FOOT, color="ink", width=style.CTRL)
    a.right_angle(FOOT, o, R)
    a.label(FOOT / 2, r"r_\perp", pos="above left")
    a.arrow(o, R, label=r"\mathbf{r}", pos="below", at=0.55)
    a.arrow(R, R + PV, color="accent", width=style.CURVE, label=r"\mathbf{p}", pos="right", at=0.6)
    a.angle(R, R + R / np.linalg.norm(R), R + PV, label=r"\phi", r=13)
    a.point(o, "O", pos="below left")
    a.point(R, r=2.6)
    a.caption = r"the plane of $\mathbf{r}$ and $\mathbf{p}$"
    b.camera = Camera(-55, 22)
    r3 = np.array([R[0], R[1], 0.0])
    p3 = np.array([PV[0], PV[1], 0.0])
    L = np.cross(r3, p3)
    b.polygon3([(-0.4, -0.9, 0), (3.2, -0.9, 0), (3.2, 2.3, 0), (-0.4, 2.3, 0)], fill="muted", k=0.88,
               opacity=0.5, edge="muted")
    b.arrow3((0, 0, 0), r3, label=r"\mathbf{r}", pos="below")
    b.arrow3(r3, r3 + p3, color="accent", label=r"\mathbf{p}", pos="right")
    b.arrow3((0, 0, 0), 2.0 * L / np.linalg.norm(L), color="accent", label=r"\mathbf{L}", pos="right")
    b.point((0, 0, 0), "O", pos="left")
    b.caption = r"$\mathbf{L}$ at right angles to $\mathbf{r}$ and $\mathbf{p}$"
