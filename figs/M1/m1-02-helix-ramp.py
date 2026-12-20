"""M1, Chapter 2, fig:helix-ramp.

A car on the spiral ramp of a car park: r(t) = (R cos wt, R sin wt, ct) with R = 12 m, one turn in 20 s and a rise of
3.0 m for each turn (c = 0.15 m/s). The velocity is tangent to the helix; the acceleration is horizontal and points to
the axis, of size R w^2 = 1.18 m/s^2.
"""

import math

import numpy as np

from phb.figlib import HALF, figure

R, W, C = 12.0, 2 * math.pi / 20, 0.15
assert abs(math.hypot(R * W, C) - 3.773) < 1e-3 and abs(R * W * W - 1.184) < 1e-3


def r(t):
    return np.array([R * math.cos(W * t), R * math.sin(W * t), C * t])


ALT = ("A helix winds up around a vertical axis for two turns. At one point on it the velocity arrow is along the "
       "helix, and the acceleration arrow is horizontal and points to the axis.")


@figure("m1-02-helix-ramp", size=(HALF, 2.8), view=(-30, 18), alt=ALT)
def helix(c):
    ts = np.linspace(0, 40, 400)
    pts = [r(t) for t in ts]
    for k in range(len(pts) - 1):
        c.segment3(pts[k], pts[k + 1], color="ink", width=0.8)
    c.segment3((0, 0, -0.5), (0, 0, 7.5), color="muted", width=0.5, dash="dashed")
    t0 = 25.0
    p = r(t0)
    vel = np.array([-R * W * math.sin(W * t0), R * W * math.cos(W * t0), C])
    acc = -W * W * np.array([R * math.cos(W * t0), R * math.sin(W * t0), 0.0])
    c.segment3(p, p + 2.0 * vel, color="ink", width=1.0, arrow=True)
    c.label(p + 2.0 * vel, r"\mathbf{v}", pos="above")
    c.segment3(p, p + 6.0 * acc, color="accent", width=1.2, arrow=True)
    c.label(p + 3.0 * acc, r"\mathbf{a}", pos="above", color="accent")
    c.segment3((0, 0, C * t0), p, color="muted", width=0.4, dash="dotted")
    c.point(p, None)
    c.label(np.array([0, 0, C * t0]) + 0.2 * (p - np.array([0, 0, C * t0])), "R", pos="below")
