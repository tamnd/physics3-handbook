"""E1, Chapter 8, fig:bsv-solenoid. (a) A solenoid of radius R and length 8R with 40 turns, cut along its axis. Its
field is the sum of the exact fields of the 40 loops (coil: loop_field with the elliptic integrals), and the field lines
are traced with RK4 steps. They start on the middle plane at radii that cut the flux inside into equal parts, so
their density shows the strength of the field. At the centre the field agrees to 0.5 percent with the formula of a finite solenoid,
mu0 n I L/sqrt(L^2 + 4R^2) = 0.970 mu0 n I (assert, in the units of loop_field: mu0 I/(2R) for each loop, so mu0 n I
is 2 R n = 2 x 40/8 = 10 of them), and 0.6R off the axis it is within 2 percent of the centre value (assert). (b) The middle of a
long solenoid with the rectangular Amperian loop abcd: ab of length h inside along B, cd outside."""

import math

import numpy as np
from _e1_08 import coil, flux_starts, line_rz, side_view, solenoid_axis, wire_in, wire_out

from phb.figlib import FULL, figure, style

NT, LEN = 40, 8.0
ZS = [-LEN / 2 + LEN / NT * (k + 0.5) for k in range(NT)]
FIELD = coil(ZS)
B0 = 2.0 * NT / LEN
assert abs(FIELD(0.0, 0.0)[1] / (B0 * float(solenoid_axis(0.0, LEN))) - 1) < 0.005, FIELD(0.0, 0.0)
assert abs(FIELD(0.6, 0.0)[1] / FIELD(0.0, 0.0)[1] - 1) < 0.02
BOX = (0.0, 4.2, -6.2, 6.2)
STARTS = flux_starts(lambda r, z: np.array([FIELD(float(x), 0.0)[1] for x in r]), 0.9, 6, steps=200)
WIRES = [(1.0, z) for z in ZS]
LINES = [line_rz(FIELD, (s, 0.0), BOX, h=0.05, nmax=3000, wires=WIRES, stop_wire=0.05) for s in STARTS]

ALT = ("(a) A long solenoid cut along its axis: a row of dots above the axis and a row of crosses below it, for the "
       "turns. Field lines run straight and evenly spaced along the inside, leave one end, spread wide outside and "
       "come back to the other end. (b) The middle part of a long solenoid with a rectangle abcd: the side ab lies "
       "inside along the field, the side cd lies outside above the row of turns, and the sides bc and da cross the "
       "turns.")


@figure("e1-08-solenoid", size=(FULL, 2.2), panels=2, ratios=(1.55, 1.0), share=False, alt=ALT)
def solenoid(a, b):
    a.view(-6.2, 6.2, -4.1, 4.1)
    a.segment((-6.2, 0), (6.2, 0), color="muted", width=style.CONSTR, dash="dashed")
    for pts in LINES:
        for flip in (False, True):
            q = side_view(pts, flip)
            a.path(q, color="accent", width=0.6)
            for x0 in (0.0, 5.0):
                k = int(np.argmin(np.abs(q[:, 0] - x0) + 10 * (np.abs(q[:, 1]) > 1.0 if x0 == 0 else 0)))
                if 0 < k < len(q) - 1 and (x0 == 0 or abs(q[k, 0] - x0) < 0.1):
                    d = q[k + 1] - q[k - 1]
                    d = d / np.linalg.norm(d)
                    a.arrow(q[k] - 0.12 * d, q[k] + 0.12 * d, color="accent", width=0.6)
    for z in ZS:
        a.point((z, 1.0), color="ink", r=1.0)
        a.point((z, -1.0), color="ink", r=1.0)
    a.segment((ZS[0], 1.0), (ZS[-1], 1.0), color="ink", width=style.CTRL)
    a.segment((ZS[0], -1.0), (ZS[-1], -1.0), color="ink", width=style.CTRL)
    a.brace((-4.0, 1.25), (4.0, 1.25), r"8R")
    a.label((5.6, 0.0), r"\mathbf{B}", pos="above", color="accent", gap=3)
    a.caption = "40 turns, length 8R"

    b.view(-2.2, 2.2, -1.45, 2.05)
    xs = np.arange(-1.875, 1.9, 0.25)
    for x in xs:
        wire_out(b, (x, 1.0), r=0.08)
        wire_in(b, (x, -1.0), r=0.08)
    for y in (-0.5, 0.0, 0.5):
        b.arrow((-2.1, y), (2.1, y), color="accent", width=0.7)
    b.label((2.1, -0.5), r"\mathbf{B}", pos="below left", color="accent", gap=2)
    A, B_, C, D = (-0.9, 0.25), (0.9, 0.25), (0.9, 1.7), (-0.9, 1.7)
    b.path([A, B_, C, D], color="ink", width=style.CURVE, closed=True)
    for p, q in ((A, B_), (B_, C), (C, D), (D, A)):
        m = 0.5 * (np.array(p) + np.array(q))
        d = (np.array(q) - np.array(p)) / np.linalg.norm(np.array(q) - np.array(p))
        b.arrow(m - 0.08 * d, m + 0.1 * d, color="ink", width=style.CURVE)
    for p, t, ps in ((A, "a", "below left"), (B_, "b", "below right"), (C, "c", "above right"), (D, "d", "above left")):
        b.label(p, t, pos=ps, gap=2)
    b.brace((0.9, 0.25), (-0.9, 0.25), "h")
    b.caption = "the Amperian loop abcd"
