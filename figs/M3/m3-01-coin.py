"""M3, Chapter 1, fig:cns-coin. A coin rolling upright on a table, drawn in space through a camera of the figure
library (an orthographic view from the side and above). The point of contact is at (x, y), the heading psi is the
angle of the plane of the coin from the x axis, and the angle phi through which the coin has turned about its axle
is shown by a mark on its rim."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib.space import Camera

CAM = Camera(-62.0, 24.0)
PSI = math.radians(35)
PHI = math.radians(115)
R = 0.6
C = np.array([1.3, 0.8, 0.0])
H = np.array([math.cos(PSI), math.sin(PSI), 0.0])
Z = np.array([0.0, 0.0, 1.0])
O = C + R * Z                                    # the centre of the coin


def P(q):
    return CAM.project(np.asarray(q, float))


def rim(a):
    """The point of the rim at the angle a, measured from the point of contact, against the rolling."""
    return O + R * (-math.sin(a) * H - math.cos(a) * Z)


ALT = ("A table seen from above at a slant, with x and y axes on it. A coin stands upright on the table. Dashed "
       "lines from its point of contact meet the axes, and the point is marked x, y. An arrow on the table along "
       "the plane of the coin makes the angle psi with a dashed line parallel to the x axis. A dot on the rim of "
       "the coin and a radius to it make the angle phi with the radius to the point of contact.")


@figure("m3-01-coin", size=(0.75 * FULL, 2.5), alt=ALT)
def coin(c):
    table = [(-0.3, -0.3, 0), (2.6, -0.3, 0), (2.6, 2.0, 0), (-0.3, 2.0, 0)]
    c.path([P(q) for q in table], color="muted", width=style.CONSTR, closed=True, fill=tint("muted", 0.92))
    for e, name, pos in (((2.3, 0, 0), "x", "below right"), ((0, 1.5, 0), "y", "left")):
        c.arrow(P((0, 0, 0)), P(e), color="ink", width=style.AXIS)
        c.label(P(e), name, pos=pos, gap=2)
    c.segment(P(C), P((C[0], 0, 0)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(P(C), P((0, C[1], 0)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(P(C), P(C + (0.8, 0, 0)), color="muted", width=style.CTRL, dash="dashed")
    arc = [C + 0.45 * np.array([math.cos(a), math.sin(a), 0.0]) for a in np.linspace(0, PSI, 20)]
    c.path([P(q) for q in arc], color="ink", width=style.CTRL)
    c.label(P(C + 0.45 * np.array([math.cos(PSI / 2), math.sin(PSI / 2), 0])), r"\psi", pos="right", gap=2)
    disc = [rim(a) for a in np.linspace(0, 2 * math.pi, 145)]
    c.path([P(q) for q in disc], color="ink", width=style.CURVE, closed=True, fill=tint("accent", 0.85))
    c.segment(P(O), P(C), color="ink", width=style.CTRL)
    c.segment(P(O), P(rim(PHI)), color="ink", width=style.CTRL)
    marc = [O + 0.25 * (rim(a) - O) / R for a in np.linspace(0, PHI, 30)]
    c.path([P(q) for q in marc], color="ink", width=style.CTRL)
    c.label(P(O + 0.25 * (rim(PHI / 2) - O) / R), r"\phi", pos="auto", gap=2)
    c.point(P(rim(PHI)), color="accent", r=2.4)
    c.arrow(P(C), P(C + 0.95 * H), color="accent", width=style.VECTOR)
    c.point(P(C), r=1.8)
    c.label(P(C), "(x, y)", pos="below", gap=4)
