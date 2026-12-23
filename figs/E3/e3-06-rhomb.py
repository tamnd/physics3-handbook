"""E3, Chapter 6, fig:frs-rhomb. A Fresnel rhomb of glass with n = 1.5168, seen from the side.

The rhomb is a parallelogram whose acute angles are 55.2 degrees (marked at the upper left corner). In its own frame
the long faces are horizontal and the end faces are at right angles to the beam, which runs at 90 - 55.2 = 34.8
degrees to the long faces: it enters the left end face along its normal, meets the top face at 55.2 degrees, the
bottom face at 55.2 degrees, and leaves the right end face along its normal (asserted: the angles of incidence are
55.2 degrees, the beam leaves parallel to the incoming one). The whole drawing is turned so that the beam outside is
horizontal. At 55.2 degrees each total reflection gives Delta = 45 degrees (asserted with tir_phases), marked at both
reflections.

The small pictures above the beam show the field as seen looking along the beam, with the plane of the page
vertical (dotted): linear at 45 degrees to the page before the rhomb and
circular after it.
"""

import math

import numpy as np

from _e3_06 import N_GLASS, W, ray
from _e3_06b import CROSS45, tir_phases
from phb.figlib import figure, style

ANG = round(CROSS45[1], 1)
assert N_GLASS == 1.5168 and ANG == 55.2 and round(tir_phases(ANG)[2]) == 45
BETA = 90.0 - ANG                                  # the beam against the long faces
HH = 1.0                                           # the distance between the long faces
cb, sb = math.cos(math.radians(BETA)), math.sin(math.radians(BETA))
DIR0 = np.array([cb, sb])
ROT = np.array([[cb, sb], [-sb, cb]])              # turns DIR0 into (1, 0)


def R(p):
    return ROT @ np.asarray(p, float)


assert np.allclose(R(DIR0), [1.0, 0.0])
RUN = HH / math.tan(math.radians(BETA))            # the run along the faces from one long face to the other
A = np.array([0.0, HH / 2])                        # where the beam enters
P1 = A + (HH / 2) / sb * DIR0                      # on the top face
P2 = P1 + np.array([RUN, -HH])                     # on the bottom face
B = P2 + (HH / 2) / sb * DIR0                      # where it leaves
END = np.array([-sb, cb])                          # along the end faces
assert abs(P1[1] - HH) < 1e-12 and abs(P2[1]) < 1e-12 and abs(B[1] - HH / 2) < 1e-12


def _corners():
    t = (HH / 2) / cb
    return [A - t * END, B - t * END, B + t * END, A + t * END]   # lower left, lower right, upper right, upper left


C = _corners()
assert abs(C[0][1]) < 1e-12 and abs(C[3][1] - HH) < 1e-12
_acute = math.degrees(math.acos((C[2] - C[3]) @ (C[0] - C[3]) / np.linalg.norm(C[2] - C[3]) /
                                np.linalg.norm(C[0] - C[3])))
assert round(_acute, 1) == ANG

ALT = ("A Fresnel rhomb seen from the side: a slanted block of glass shaped like a parallelogram with acute angles of "
       "55.2 degrees. A horizontal beam enters the left end face along its normal, reflects totally at one long "
       "face and then at the other, each time at 55.2 degrees, and leaves the right end face horizontal again, "
       "parallel to the incoming beam and lower. Each reflection is marked Delta = 45 degrees. Small pictures of the "
       "field seen along the beam show a line at 45 degrees before the rhomb "
       "and a circle after it.")


def _icon(c, p, kind, s=0.3):
    """The field seen along the beam, in a small square of half size s at p."""
    p = np.asarray(p, float)
    c.path([p + (-s, -s), p + (s, -s), p + (s, s), p + (-s, s)], color="muted", width=style.CONSTR, closed=True,
           fill="white")
    c.segment(p + (0, -0.85 * s), p + (0, 0.85 * s), color="muted", width=style.CONSTR, dash="dotted")
    a = 0.72 * s
    if kind == "linear":
        d = a * np.array([1.0, 1.0]) / math.sqrt(2)
        c.arrow(p - d, p + d, color="accent", width=style.VECTOR, both=True)
    else:
        rx, ry = (a, a) if kind == "circular" else (a, 0.45 * a)
        rot = math.radians(45.0 if kind != "circular" else 0.0)
        ts = np.linspace(0, 2 * math.pi, 73)
        pts = [p + (rx * math.cos(t) * math.cos(rot) - ry * math.sin(t) * math.sin(rot),
                    rx * math.cos(t) * math.sin(rot) + ry * math.sin(t) * math.cos(rot)) for t in ts]
        c.path(pts, color="accent", width=style.VECTOR)
        c.arrow(pts[17], pts[19], color="accent", width=style.VECTOR)


@figure("e3-06-rhomb", size=(W(1.0), 2.3), alt=ALT)
def rhomb(c):
    c.path([R(q) for q in C], color="ink", width=style.CTRL, closed=True, fill="muted!30")
    a, p1, p2, b = R(A), R(P1), R(P2), R(B)
    pin, pout = a + (-1.6, 0.0), b + (1.6, 0.0)
    ray(c, pin, a, width=style.CURVE, at=0.5)
    c.segment(a, p1, color="accent", width=style.CURVE)
    ray(c, p1, p2, width=style.CURVE, at=0.5)
    c.segment(p2, b, color="accent", width=style.CURVE)
    ray(c, b, pout, width=style.CURVE, at=0.7)
    # the normals of the long faces at the two reflections, and the angles of incidence
    up = R((0.0, 1.0))
    for p, n in ((p1, -up), (p2, up)):
        c.segment(p, p + 0.6 * n, color="muted", width=style.CONSTR, dash="dashed")
    c.angle(p1, a, p1 - 0.6 * up, f"{ANG:.1f}^\\circ", r=18)
    c.angle(p2, p2 + 0.6 * up, p1, f"{ANG:.1f}^\\circ", r=18)
    c.label(p1, r"\Delta = 45^\circ", pos=20, gap=5)
    c.label(p2, r"\Delta = 45^\circ", pos=200, gap=6)
    # the acute angle of the block at its upper left corner
    ul, ur, ll = R(C[3]), R(C[2]), R(C[0])
    c.angle(ul, ll, ur, r=14)
    c.label(ul + (0.24, -0.44), f"{ANG:.1f}^\\circ", pos="center")
    # the field along the beam
    _icon(c, pin + (0.55, 0.55), "linear")
    _icon(c, pout + (-0.55, 0.55), "circular")
    c.text(pin + (0.55, 0.85), "linear", pos="above", gap=3)
    c.text(pout + (-0.55, 0.85), "circular", pos="above", gap=3)
    # the index, on a short leader from inside the block to below it
    q0, q1 = R((1.0, 0.25)), R((1.0, -0.45))
    c.segment(q0, q1, color="muted", width=style.CONSTR)
    c.label(q1, r"n = 1.5168", pos="below left", gap=2)
