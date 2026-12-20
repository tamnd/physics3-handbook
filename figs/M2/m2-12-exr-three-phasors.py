"""M2, Chapter 12, exercise exr:itf-three-phasors. Three sources of the same amplitude, each wave a phase step phi
after the one before, at one far point: three arrows of the same length head to tail, each turned by phi from the one
before, and their sum. Drawn for phi = 50 deg, a general step (not one of the answers)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Three arrows of the same length placed head to tail. The first points to the right; the second is turned "
       "counterclockwise by an angle marked phi; the third is turned by phi again. A red arrow, the sum, goes from "
       "the tail of the first to the head of the third.")

PHI = math.radians(50)


@figure("m2-12-exr-three-phasors", size=(0.5 * FULL, 1.7), alt=ALT)
def three(c):
    pts = [np.zeros(2)]
    for j in range(3):
        pts.append(pts[-1] + np.array([math.cos(j * PHI), math.sin(j * PHI)]))
    for j in range(3):
        c.arrow(pts[j], pts[j + 1], color="ink", width=style.VECTOR)
        if j:
            c.label(pts[j] + (0.65 if j == 1 else 0.75) * (pts[j + 1] - pts[j]), "A_1", pos="right", gap=4)
        else:
            c.label((pts[j] + pts[j + 1]) / 2, "A_1", pos="below", gap=2)
    c.arrow(pts[0], pts[3], color="accent", width=style.CURVE)
    c.text((pts[0] + pts[3]) / 2, "sum", pos="above left", color="accent", gap=3)
    for j in (1, 2):
        p, q = pts[j - 1], pts[j]
        u = (q - p) / np.linalg.norm(q - p)
        c.path([q, q + 0.5 * u], color="muted", width=style.CONSTR, dash="dotted")
        c.angle(q, q + u, pts[j + 1], label="\\phi", r=14)
