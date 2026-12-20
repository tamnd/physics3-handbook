"""E1, Chapter 7, fig:mag-torque-loop. The torque on a rectangular loop in a uniform field.

B = B x. The loop turns about the z axis; its normal n = (cos theta, sin theta, 0) and its in-plane horizontal
direction t = (-sin theta, cos theta, 0). The side of length a at +(b/2) t carries the current up (+z) and the side
at -(b/2) t carries it down, so that the current goes round n by the right-hand rule. The forces are
I a z x B = +I a B y and -I a B y, and the torque about z is -I a b B sin(theta) z = (m x B)_z: it turns n toward B.
(a) An oblique drawing with the depth y drawn up and to the left. (b) The view from above, along the axis.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_07 import into, outof

TH = math.radians(50)
A_, B_ = 1.5, 1.1                    # the sides a (along the axis) and b
N = np.array([math.cos(TH), math.sin(TH), 0.0])
T = np.array([-math.sin(TH), math.cos(TH), 0.0])
BF = np.array([1.0, 0, 0])
Z = np.array([0, 0, 1.0])

F1 = np.cross(Z, BF)                  # on the side at +(b/2) t, current up
assert np.allclose(F1, [0, 1, 0])
assert np.allclose(np.cross(T, Z), N)                      # the current goes round n
tau = np.cross(B_ / 2 * T, F1) + np.cross(-B_ / 2 * T, -F1)
assert np.allclose(tau, np.cross(A_ * B_ * N, BF) / A_)     # tau = m x B with I a B = 1
assert tau[2] < 0                                           # clockwise from above: n turns toward B

ALT = ("Two panels. The first is a drawing in space of a rectangular loop that can turn about a vertical dashed "
       "axis through its centre. Arrows of a uniform field B point to the right. The current goes up one vertical "
       "side and down the other. The force on one vertical side points into the drawing and the force on the other "
       "side points out of it. The second panel shows the loop from above, along the axis: a line between two "
       "dots, one with the current out of the page and one into the page. The field B points to the right, and the "
       "normal n of the loop is at the angle theta from B. The forces I a B point up and down, and each has the "
       "lever arm b over 2 times sine theta from the axis. A curved arrow shows the torque, which turns n toward B.")

K, PHI = 0.55, math.radians(32)


def P(p):
    """The oblique drawing of the point p = (x, y, z): y goes into the page, up and to the left."""
    x, y, z = p
    return np.array([x - K * y * math.cos(PHI), z + K * y * math.sin(PHI)])


@figure("e1-07-torque-loop", size=(FULL * 0.95, 2.5), panels=2, share=False, alt=ALT)
def torque_loop(a, b):
    # (a) the loop in space
    for z in (-1.05, -0.45, 0.45, 1.05):
        a.arrow(P((-1.7, 0, z)), P((1.7, 0, z)), color="accent", width=style.CTRL)
    a.label(P((1.7, 0, 1.05)), r"\mathbf{B}", pos="right", color="accent")
    a.segment(P((0, 0, -1.25)), P((0, 0, 1.25)), color="muted", width=style.CONSTR, dash="dashed")
    s1, s2 = B_ / 2 * T, -B_ / 2 * T
    h = A_ / 2 * Z
    corners = [s1 - h, s1 + h, s2 + h, s2 - h]
    a.polygon([P(p) for p in corners], color="ink", width=1.4)
    ph.current(a, P(s1 - h), P(s1 + h), side=1, label="I")
    ph.current(a, P(s2 + h), P(s2 - h), side=1, label=None)
    ph.force(a, P(s1), P(s1 + 0.9 * F1) - P(s1))
    ph.force(a, P(s2), P(s2 - 0.9 * F1) - P(s2))
    a.label(P(s1 + 0.9 * F1), r"\mathbf{F}", pos="right", color="accent")
    a.label(P(s2 - 0.9 * F1), r"\mathbf{F}", pos="left", color="accent")
    a.label(P(s2 + 0.25 * Z), "a", pos="right")
    a.label(P(s1 / 2 + h), "b", pos="above")
    a.caption = "the loop"

    # (b) from above, along the axis
    for y in (-1.2, -0.6, 0.6, 1.2):
        b.arrow((-1.5, y), (1.5, y), color="accent", width=style.CTRL)
    b.label((1.5, 1.2), r"\mathbf{B}", pos="right", color="accent")
    p1, p2 = s1[:2], s2[:2]
    b.segment(p2, p1, color="ink", width=1.4)
    outof(b, p1, r=0.08, color="ink")
    into(b, p2, r=0.08, color="ink")
    ph.force(b, p1 + (0, 0.1), (0, 0.45), r"IaB", pos="left")
    ph.force(b, p2 - (0, 0.1), (0, -0.45), r"IaB", pos="right")
    # the lines of action of the forces and the lever arm
    b.segment((p1[0], -1.0), (p1[0], 1.0), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((0.0, 0.0), (1.0, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(b, (p1[0], -0.25), (0.0, -0.25))
    b.label((p1[0] / 2, -0.25), r"(b/2)\sin\theta", pos="below", size="footnotesize")
    b.arrow((0, 0), 0.85 * N[:2], color="ink", width=style.VECTOR)
    b.label(0.85 * N[:2], r"\hat{\mathbf{n}}", pos="right")
    b.angle((0, 0), (1, 0), N[:2], label=r"\theta", r=14)
    b.arc((0, 0), 1.05, math.degrees(TH) - 28, math.degrees(TH) - 6, color="ink", width=style.CTRL, arrow="<-")
    b.label(1.05 * np.array([math.cos(TH - 0.5), math.sin(TH - 0.5)]), r"\tau", pos="right")
    b.point((0, 0), r=1.6)
    b.caption = "seen along the axis"
