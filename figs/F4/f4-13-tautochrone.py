"""F4, Chapter 13, fig:var-tautochrone. Three beads on the cycloid reach the lowest point together.

The cycloid of the race, R = 0.5172 m, one whole arch, to scale with the depth downward. Beads let go together from
phi0 = 0 (the start), pi/2 (the depth R = 0.517 m) and 2 pi/3 (1.5 R = 0.776 m). Measured along the track from the
lowest point, a bead is at s = 4 R cos(phi/2), and s = s0 cos(w t) with w = sqrt(g/4R) = 2.178 /s: the starts
s0 = 2.069, 1.463 and 1.034 m, and at 0.30 s the beads are at 0.794 of these. All three reach s = 0 at
pi sqrt(R/g) = 0.721 s.
(a) The beads when let go (hollow) and at 0.30 s (filled), with an arrow beside the track for the way each has come.
(b) s against t for the three beads, with the time 0.30 s dashed.
"""

import math

import numpy as np
from _f4_13 import G, R, T_BOTTOM, cycloid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1 = 0.30
W = math.sqrt(G / (4 * R))
STARTS = (0.0, math.pi / 2, 2 * math.pi / 3)
S0 = [4 * R * math.cos(p / 2) for p in STARTS]
assert [round(s, 3) for s in S0] == [2.069, 1.463, 1.034] and round(T_BOTTOM, 3) == 0.721
assert abs(W * T_BOTTOM - math.pi / 2) < 1e-12 and round(math.cos(W * T1), 3) == 0.794
assert [round(R * (1 - math.cos(p)), 3) for p in STARTS[1:]] == [0.517, 0.776]

ALT = ("(a) One arch of the cycloid, from the start at the top left down to its lowest point and up again. Three "
       "hollow dots mark where beads are let go: at the start, half way down and lower still. Three filled dots, "
       "each a little further down the track, mark them 0.30 seconds later, with small arrows beside the track. "
       "The lowest point is marked t = 0.721 seconds. (b) A graph of the distance from the lowest point along "
       "the track against time for the three beads: three cosine curves that start at 2.07, 1.46 and 1.03 metres "
       "and all reach zero at 0.721 seconds.")


def phi_at(s):
    return 2 * math.acos(min(1.0, s / (4 * R)))


def P(phi):
    x, y = cycloid(phi, R)
    return np.stack([np.atleast_1d(x), -np.atleast_1d(y)], axis=1)


def out(phi):
    n = np.stack([-np.sin(phi), -(1 - np.cos(phi))], axis=1)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


@figure("f4-13-tautochrone", size=(FULL, 2.2), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def tauto(a, b):
    a.path(P(np.linspace(0, 2 * math.pi, 300)), color="accent", width=style.CURVE)
    a.path([(-0.1, 0), (2 * math.pi * R + 0.1, 0)], color="light", width=style.CONSTR, dash="dashed")
    for p0, s0 in zip(STARTS, S0):
        p1 = phi_at(s0 * math.cos(W * T1))
        ph_ = np.linspace(max(p0, 0.12), p1 - 0.08, 40)
        a.path(P(ph_) + 0.08 * out(ph_), color="ink", width=style.CTRL, arrow="->")
        a.point(P(p0)[0], hollow=True, r=2.2)
        a.point(P(p1)[0], r=2.2)
    bottom = P(math.pi)[0]
    a.point(bottom, hollow=True, r=2.6)
    a.label(bottom, f"t = {T_BOTTOM:.3f}\\,\\mathrm{{s}}", pos="below", gap=3)
    a.caption = "three beads"

    f = ph.Frame(b, (0, 0.78), (0, 2.3), box=(0, 0, 2.4, 2.0))
    f.axes("t", "s", "s", "m", xticks=(0, T1, T_BOTTOM), yticks=(0, 1, 2), xticklabels=("0", "0.30", "0.721"))
    b.path(f.pts([T1, T1], [0, 2.3]), color="muted", width=style.CTRL, dash="dashed")
    ts = np.linspace(0, T_BOTTOM, 120)
    for s0 in S0:
        f.curve((ts, s0 * np.cos(W * ts)), color="ink")
        f.point(T1, s0 * math.cos(W * T1), r=2.0)
    b.caption = "distance from the lowest point"
