"""M3, Chapter 1, fig:cns-dome. A block of ice slides from the top of a smooth dome of radius R (a half circle on the
ground). It follows the dome to the angle 48.2 degrees from the top, cos theta = 2/3, at the height 2R/3, and then
flies on the parabola that starts along the tangent with v^2 = 2gR/3, computed here with g = R = 1."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TH = math.acos(2 / 3)
V = math.sqrt(2 / 3)                        # in units of sqrt(gR)
P = np.array([math.sin(TH), math.cos(TH)])  # where it leaves


def flight(t):
    return P + np.array([V * math.cos(TH) * t, -V * math.sin(TH) * t - 0.5 * t * t])


# the time at which the flight meets the ground
T_END = (-V * math.sin(TH) + math.sqrt((V * math.sin(TH)) ** 2 + 2 * P[1])) * 1.0
assert abs(flight(T_END)[1]) < 1e-9

ALT = ("A half circle of radius R standing on the ground, the dome. A small block sits at the top. A line along "
       "the dome from the top to a point on the right shows where the block slides, and a dashed parabola goes "
       "from that point to the ground. A dashed radius to the point makes the angle theta with the vertical. A "
       "dashed level line at that point is marked two R over three above the ground.")


@figure("m3-01-dome", size=(0.65 * FULL, 2.2), alt=ALT)
def dome(c):
    c.view(-1.25, 2.15, -0.2, 1.35)
    ph.ground(c, -1.2, 2.1, 0.0)
    arc = [np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, math.pi, 181)]
    c.path(arc + [np.array([-1.0, 0.0])], color="ink", width=style.CURVE, closed=True, fill=tint("muted", 0.88))
    ph.block(c, (0, 1.06), 0.14, 0.12)
    slide = [np.array([math.sin(a), math.cos(a)]) * 1.02 for a in np.linspace(0.12, TH, 40)]
    c.path(slide, color="accent", width=style.CURVE, arrow="->")
    fl = [flight(t) for t in np.linspace(0, T_END, 60)]
    c.path(fl, color="accent", width=style.CURVE, dash="dashed")
    c.point(P, color="accent")
    c.segment((0, 0), P, color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (0, 1.0), color="muted", width=style.CTRL, dash="dashed")
    c.angle((0, 0), P, (0, 1), r"\theta", r=16)
    q = np.array([math.cos(2.3), math.sin(2.3)])
    c.segment((0, 0), q, color="ink", width=style.CTRL)
    c.label(q / 2, "R", pos="below left", gap=2)
    ph.dimension(c, (1.75, 0.0), (1.75, P[1]), "2R/3", offset=0.0)
    c.segment(P, (1.85, P[1]), color="muted", width=style.CTRL, dash="dashed")
