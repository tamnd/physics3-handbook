"""M3, Chapter 1, fig:cns-rigid-points. Three points A, B and C of a rigid body, not on one line, with their three
fixed distances, and a fourth point P fixed by its distances to them (dashed)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A lumpy rigid body drawn in outline. Three points A, B and C inside it are joined by solid lines into a "
       "triangle. A fourth point P is joined to A, B and C by dashed lines.")


@figure("m3-01-rigid-points", size=(0.8 * FULL, 2.0), alt=ALT)
def rigid(c):
    t = np.linspace(0, 2 * math.pi, 160)
    rr = 1.0 + 0.12 * np.cos(3 * t + 0.4) + 0.06 * np.sin(5 * t)
    c.path(np.stack([1.6 * rr * np.cos(t), rr * np.sin(t)], axis=1), color="ink", width=ph.PART, closed=True,
           fill=tint("muted", 0.88))
    A, B, C, P = (np.array(v) for v in ((-0.9, -0.35), (0.7, -0.5), (-0.1, 0.6), (1.0, 0.35)))
    c.polygon([A, B, C], color="accent", width=style.CURVE)
    for q in (A, B, C):
        c.segment(P, q, color="ink", width=style.CTRL, dash="dashed")
    for q, name, pos in ((A, "A", "left"), (B, "B", "below"), (C, "C", "above"), (P, "P", "right")):
        c.point(q, name, pos=pos, r=2.0)
