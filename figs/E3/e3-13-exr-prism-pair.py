"""E3, Chapter 13, fig:lim-exr-prism-pair. Two thin prisms of different glasses with their apexes on opposite sides.

A sketch with the angles drawn much larger than they are, in the units of the drawing. The first prism, apex up, has
the corners (-1.2, -0.8), (-0.2, -0.8) and (-0.7, 0.9); the second, apex down, shares the slanted face from (-0.7, 0.9)
to (-0.2, -0.8) and has its third corner at (0.3, 0.9). A ray comes in level at y = 0.05 and is traced with Snell's law
through both prisms, with the indices 1.52 and 1.80 of the drawing. The first prism bends it down, towards its base,
and the second bends it back up (asserted: the ray turns down at the first face and leaves above the line along which
it would have gone on from the first prism). The apex angles A1 and A2 are marked with arcs.
"""

import math

import numpy as np

from _e3_13 import W
from phb.figlib import figure, style

P1 = [np.array(p) for p in ((-1.2, -0.8), (-0.2, -0.8), (-0.7, 0.9))]
P2 = [np.array(p) for p in ((-0.7, 0.9), (-0.2, -0.8), (0.3, 0.9))]
N1, N2 = 1.52, 1.80


def hit(p, d, a, b):
    """The point where the ray p + t d meets the line through a and b."""
    m = np.array([d, a - b]).T
    t, _ = np.linalg.solve(m, a - p)
    return p + t * d


def snell(d, a, b, n1, n2):
    """The direction of the ray d after it crosses the face ab from the index n1 into n2."""
    e = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-e[1], e[0]])
    if nrm @ d > 0:
        nrm = -nrm
    ci = -(nrm @ d)
    r = n1 / n2
    k = 1 - r * r * (1 - ci * ci)
    assert k > 0
    return r * d + (r * ci - math.sqrt(k)) * nrm


A = np.array([-1.6, 0.05])
D0 = np.array([1.0, 0.0])
B = hit(A, D0, P1[0], P1[2])
D1 = snell(D0, P1[0], P1[2], 1.0, N1)
C = hit(B, D1, P1[1], P1[2])
D2 = snell(D1, P1[1], P1[2], N1, N2)
E = hit(C, D2, P2[1], P2[2])
D3 = snell(D2, P2[1], P2[2], N2, 1.0)
F = E + 1.3 * D3
assert D1[1] < 0 and D3[1] > D1[1]
APEX1 = math.degrees(math.acos((P1[0] - P1[2]) @ (P1[1] - P1[2])
                               / np.linalg.norm(P1[0] - P1[2]) / np.linalg.norm(P1[1] - P1[2])))

ALT = ("A sketch, angles drawn larger than they are. Two prisms are put together along a slanted face: the first, of "
       "N-BK7, has its apex at the top, and the second, of N-SF11, has its apex at the bottom. A level ray comes in from "
       "the left, bends down in the first prism and is bent back up by the second, then leaves to the right. The apex "
       "angles A 1 and A 2 are marked.")


@figure("e3-13-exr-prism-pair", size=(W(0.8), 1.4), alt=ALT)
def exr_prism_pair(c):
    c.polygon(P1, fill="muted!20", color="ink", width=style.CTRL)
    c.polygon(P2, fill="muted!45", color="ink", width=style.CTRL)
    c.arrow(A, A + 0.6 * (B - A), color="accent", width=style.CURVE)
    c.segment(A + 0.6 * (B - A), B, color="accent", width=style.CURVE)
    c.segment(B, C, color="accent", width=style.CURVE)
    c.segment(C, E, color="accent", width=style.CURVE)
    c.arrow(E, F, color="accent", width=style.CURVE)
    a1 = math.degrees(math.atan2(*(P1[0] - P1[2])[::-1]))
    b1 = math.degrees(math.atan2(*(P1[1] - P1[2])[::-1]))
    c.arc(P1[2], 0.35, a1, b1, color="ink", width=style.CTRL)
    c.label(P1[2] + 0.35 * np.array([0.0, -1.0]), r"A_1", pos="below", gap=1)
    a2 = math.degrees(math.atan2(*(P2[0] - P2[1])[::-1]))
    b2 = math.degrees(math.atan2(*(P2[2] - P2[1])[::-1]))
    c.arc(P2[1], 0.35, b2, a2, color="ink", width=style.CTRL)
    c.label(P2[1] + 0.35 * np.array([0.0, 1.0]), r"A_2", pos="above", gap=1)
    c.text((-0.95, -0.8), "N-BK7", pos="below", gap=3)
    c.text((0.05, 0.9), "N-SF11", pos="above", gap=3)
