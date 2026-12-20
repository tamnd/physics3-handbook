"""E1, Chapter 3, fig:gau-solid-angle. A thin cone from the charge q (cross-section). It cuts the unit sphere in the
solid angle dOmega, the sphere of radius r in the area r^2 dOmega, and a tilted patch dA, whose normal makes the
angle alpha with r-hat, in dA = r^2 dOmega / cos(alpha) (assert, to first order in the width of the cone)."""

import math

import numpy as np
from _e1_03 import charge

from phb.figlib import WIDE, figure, style

A0, A1 = math.radians(14.0), math.radians(26.0)      # the edges of the cone
AM = 0.5 * (A0 + A1)
RP = 3.3                                             # the distance of the patch
ALPHA = math.radians(35.0)                           # the tilt of the patch
RHAT = np.array([math.cos(AM), math.sin(AM)])
NHAT = np.array([math.cos(AM + ALPHA), math.sin(AM + ALPHA)])
P = RP * RHAT


def hit(a):
    """The point where the ray at angle a meets the plane of the patch: the points x with (x - P).n = 0."""
    u = np.array([math.cos(a), math.sin(a)])
    return (P @ NHAT) / (u @ NHAT) * u


Q0, Q1 = hit(A0), hit(A1)
DA = float(np.linalg.norm(Q1 - Q0))
assert abs(DA - RP * (A1 - A0) / math.cos(ALPHA)) / DA < 0.03

ALT = ("A thin cone from a point charge q. Near the charge it cuts a short arc of the unit circle, the solid angle "
       "d Omega. Further out it cuts an arc of radius r, of size r squared d Omega, and a tilted patch dA whose normal "
       "makes the angle alpha with the radial direction.")


@figure("e1-03-solid-angle", size=(WIDE, 2.2), alt=ALT)
def solid(c):
    for a in (A0, A1):
        u = np.array([math.cos(a), math.sin(a)])
        c.path([0.18 * u, 4.1 * u], color="ink", width=style.CTRL)
    t = np.linspace(A0, A1, 30)
    c.path(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent", width=style.CURVE)
    c.label((math.cos(A1), math.sin(A1)), r"\mathrm{d}\Omega", pos="above left", color="accent")
    t2 = np.linspace(A0 - 0.12, A1 + 0.12, 60)
    c.path(2.2 * np.stack([np.cos(t2), np.sin(t2)], axis=1), color="muted", width=style.CONSTR, dash="dashed")
    c.path(2.2 * np.stack([np.cos(t), np.sin(t)], axis=1), color="ink", width=style.CURVE)
    c.label(2.2 * RHAT, r"r^2\,\mathrm{d}\Omega", pos="right")
    tng = np.array([-NHAT[1], NHAT[0]])
    c.path([Q0 - 0.15 * tng, Q1 + 0.15 * tng], color="accent", width=style.CTRL)
    c.path([Q0, Q1], color="accent", width=style.CURVE * 1.6)
    c.label(0.5 * (P + Q0), r"\mathrm{d}A", pos="below left", color="accent")
    c.arrow(P, P + 0.75 * NHAT, color="accent", width=style.VECTOR, label=r"\hat{\mathbf{n}}", pos="above")
    c.arrow(P, P + 0.75 * RHAT, color="ink", width=style.VECTOR, label=r"\hat{\mathbf{r}}", pos="right")
    c.angle(P, P + RHAT, P + NHAT, r=16, label=r"\alpha")
    c.label(1.55 * np.array([math.cos(A0), math.sin(A0)]), r"r", pos="below")
    charge(c, (0, 0), 1, r=0.15)
    c.label((0, 0), "q", pos="below", gap=11)   # the gap of charge() is too small at this scale
