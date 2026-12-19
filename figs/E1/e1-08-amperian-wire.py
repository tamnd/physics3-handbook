"""E1, Chapter 8, fig:bsv-amperian-wire. Why the circulation of B round a long wire is mu0 I for any curve round it.
(a) The wire at the origin, current out of the page, a dashed circle and a closed curve
r(phi) = 1.55 + 0.35 cos 3phi + 0.15 sin 2phi. A short step dl of the curve between phi1 = 40 and phi2 = 52 degrees is
seen from the wire under d phi; only its part r d phi along B counts, and B r d phi = (mu0 I/2 pi) d phi.
(b) A curve that does not go round the wire (the same shape, moved to (2.6, 0) and made smaller): a thin wedge
from the wire cuts it twice, at a near step and a far step, which give the same d phi with opposite signs (the curve goes counterclockwise,
so the near step goes clockwise as seen from the wire).
The numerical circulation of B round the curve of (a) is 2 pi (that is, mu0 I) and round the curve of (b) is 0
(assert, in units of mu0 I/(2 pi))."""

import math

import numpy as np
from _e1_08 import wire_out, wires_2d

from phb.figlib import FULL, figure, style


def curve(phi, scale=1.0, centre=(0.0, 0.0)):
    r = scale * (1.55 + 0.35 * np.cos(3 * phi) + 0.15 * np.sin(2 * phi))
    return np.stack([centre[0] + r * np.cos(phi), centre[1] + r * np.sin(phi)], axis=1)


PH = np.linspace(0, 2 * math.pi, 2001)
WIRE = [(1.0, (0.0, 0.0))]


def circulation(pts):
    d = np.diff(pts, axis=0)
    mid = 0.5 * (pts[1:] + pts[:-1])
    return float(sum(wires_2d(WIRE, m) @ s for m, s in zip(mid, d)))


CA = curve(PH)
CB = curve(PH, 0.45, (2.6, 0.0))
assert abs(circulation(CA) - 2 * math.pi) < 1e-4 and abs(circulation(CB)) < 1e-4
P1, P2 = math.radians(40), math.radians(52)
S1, S2 = curve(np.array([P1, P2]))

ALT = ("(a) A wire seen end on, with its current out of the page, inside a dashed circle and a wavy closed curve. A "
       "short step dl of the curve is marked, with two lines from the wire to its ends that make a small angle d phi. "
       "(b) The same wire and a small wavy closed curve to its right that does not go round the wire. Two lines from "
       "the wire make a thin wedge that cuts the curve at a near step, marked minus, and a far step, marked plus.")


@figure("e1-08-amperian-wire", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.15), alt=ALT)
def amperian(a, b):
    a.circle((0, 0), 1.2, color="accent", width=style.CTRL, dash="dashed")
    a.path(CA, color="ink", width=style.VECTOR, closed=True)
    k = 1300
    d = CA[k + 5] - CA[k - 5]
    d = d / np.linalg.norm(d)
    a.arrow(CA[k] - 0.08 * d, CA[k] + 0.08 * d, color="ink", width=style.VECTOR)
    a.label(CA[k], "C", pos="below left", gap=4)
    for s in (S1, S2):
        a.segment((0, 0), s * 1.12, color="muted", width=style.CONSTR)
    a.arrow(S1, S2, color="accent", width=style.CURVE)
    a.label(0.5 * (S1 + S2), r"\mathrm{d}\boldsymbol{\ell}", pos="right", color="accent", gap=5)
    a.angle((0, 0), S1, S2, r"\mathrm{d}\phi", r=30)
    wire_out(a, (0, 0), r=0.12, label="I", pos="below left")
    a.caption = "a curve round the wire"

    wire_out(b, (0, 0), r=0.12, label="I", pos="below left")
    b.path(CB, color="ink", width=style.VECTOR, closed=True)
    w1, w2 = math.radians(4), math.radians(10)
    for w in (w1, w2):
        b.segment((0, 0), (3.6 * math.cos(w), 3.6 * math.sin(w)), color="muted", width=style.CONSTR)
    near = 2.6 - 0.45 * 1.6
    far = 2.6 + 0.45 * 1.75
    b.label((near * math.cos(0.12), near * math.sin(0.12)), "-", pos="above left", color="accent", gap=3)
    b.label((far * math.cos(0.12), far * math.sin(0.12)), "+", pos="above right", color="accent", gap=3)
    b.angle((0, 0), (1, math.tan(w1)), (1, math.tan(w2)), r"\mathrm{d}\phi", r=38)
    b.caption = "a curve beside the wire"
