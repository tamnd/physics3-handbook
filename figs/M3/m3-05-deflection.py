"""M3, Chapter 5, fig:orb-deflection. (a) The geometry of a deflection, drawn for the push between two charges with
b = 0.8 d: the body comes in at the impact parameter b, turns at r_min and leaves at Theta = 2 atan(d / 2b) = 64
degrees. The path is symmetric about the line through the centre and the near point; the radius turns by
phi_0 = 58 degrees from far away to the near point, and Theta = 180 - 2 phi_0. The two asymptotes meet on that line.
(b) Paths that bounce off a hard sphere of radius a at b = 0.3, 0.6 and 0.85 a; at b = 0.6 a the ray turns through
Theta = 2 acos(0.6) = 106 degrees, with b = a cos(Theta/2)."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import FULL, figure, style

B, D = 0.8, 1.0
TH = k.coulomb_angle(B, D)
PHI0 = 0.5 * (math.pi - TH)
RMIN = k.rmin_coulomb(B, D)
assert round(math.degrees(TH)) == 64 and round(math.degrees(PHI0)) == 58
APSE = RMIN * np.array([-math.cos(PHI0), math.sin(PHI0)])
CROSS = B / math.sin(PHI0) * np.array([-math.cos(PHI0), math.sin(PHI0)])   # where the asymptotes meet
P = k.coulomb_path(B, D, 2000)
assert np.allclose(P[np.argmin(np.hypot(P[:, 0], P[:, 1]))], APSE, atol=2e-3)
X0, X1, Y0, Y1 = -3.2, 2.4, -0.25, 3.2

BS = (0.3, 0.6, 0.85)


def bounce(b, a=1.0):
    """The point where a ray at the height b meets the sphere, and its direction after the bounce."""
    h = np.array([-math.sqrt(a * a - b * b), b])
    n = h / a
    v = np.array([1.0, 0.0])
    return h, v - 2 * np.dot(v, n) * n


assert round(math.degrees(math.atan2(*bounce(0.6)[1][::-1]))) == round(math.degrees(2 * math.acos(0.6))) == 106

ALT = ("Two panels. (a) A curve comes in from the left along a dashed straight line at the height b above a dot, the "
       "centre. It bends away from the centre, comes nearest at the distance r min, and leaves upward to the right "
       "along a second dashed line at the angle Theta to the first. The line from the centre to the nearest point "
       "makes the angle phi zero with the axis on the left. (b) A circle of radius a. Three straight rays come in "
       "from the left at different heights, hit the circle and bounce off like light from a mirror; the lowest ray "
       "is turned back the most.")


@figure("m3-05-deflection", size=(FULL, 2.5), panels=2, share=False, ratios=(1.25, 1.0), alt=ALT)
def deflection(a, c):
    # (a) the geometry of a deflection
    a.segment((X0, 0.0), (X1, 0.0), color="muted", width=style.CONSTR, dash="dash dot")
    a.segment((X0, B), tuple(CROSS + 1.9 * np.array([1.0, 0.0])), color="muted", width=style.CTRL, dash="dashed")
    out = np.array([math.cos(TH), math.sin(TH)])
    a.segment(tuple(CROSS), tuple(CROSS + 3.2 * out), color="muted", width=style.CTRL, dash="dashed")
    a.segment((0.0, 0.0), tuple(1.45 * APSE), color="muted", width=style.CONSTR, dash="dotted")
    a.path(k.clip_box(P, X0, X1, Y0, Y1), color="accent", width=style.CURVE)
    a.segment((0.0, 0.0), tuple(APSE), color="ink", width=style.CTRL, arrow="->")
    a.label(tuple(0.4 * APSE), r"r_\mathrm{min}", pos="right", gap=3)
    a.point((0.0, 0.0), color="ink", r=2.4)
    a.text((0.0, 0.0), "centre", pos="below", gap=4)
    a.arc((0.0, 0.0), 0.36, 180 - math.degrees(PHI0), 180, color="ink", width=style.CTRL)
    a.label((0.36 * math.cos(math.pi - PHI0 / 2), 0.36 * math.sin(math.pi - PHI0 / 2)), r"\phi_0", pos="above left",
            gap=1)
    a.arc(tuple(CROSS), 0.6, 0, math.degrees(TH), color="ink", width=style.CTRL, arrow="->")
    a.label(tuple(CROSS + 0.68 * np.array([math.cos(TH / 2), math.sin(TH / 2)])), r"\Theta", pos="right", gap=1)
    a.segment((X0 + 0.25, 0.0), (X0 + 0.25, B), color="ink", width=style.CTRL, arrow="<->")
    a.label((X0 + 0.25, B / 2), "b", pos="right", gap=2)
    a.caption = "a deflection"
    # (b) a hard sphere
    c.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE, fill="light")
    c.segment((-2.3, 0.0), (1.6, 0.0), color="muted", width=style.CONSTR, dash="dash dot")
    for b in BS:
        h, v = bounce(b)
        c.path([(-2.3, b), tuple(h)], color="accent", width=style.VECTOR)
        c.arrow(tuple(h), tuple(h + 1.1 * v), color="accent", width=style.VECTOR)
    h, v = bounce(0.6)
    c.segment((0.0, 0.0), tuple(1.45 * h), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0.0, 0.0), (0.7071, -0.7071), color="ink", width=style.CTRL)
    c.label((0.35, -0.35), "a", pos="below left", gap=1)
    c.segment((-2.05, 0.0), (-2.05, 0.6), color="ink", width=style.CTRL, arrow="<->")
    c.label((-2.05, 0.3), "b", pos="left", gap=2)
    c.caption = "a hard sphere"
