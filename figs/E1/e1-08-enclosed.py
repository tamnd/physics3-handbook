"""E1, Chapter 8, fig:bsv-enclosed. Ampere's law counts only the current through the curve. Four long wires: I1 = 2 A
and I2 = 3 A out of the page, I3 = 1 A into the page, all inside the closed curve C, and I4 = 5 A out of the page
outside it. The circulation of the total field round C, summed numerically over 4000 steps, is mu0 (2 + 3 - 1) A =
mu0 x 4 A (assert, in units of mu0/(2 pi)): the wire outside changes B on C but adds nothing to the circulation."""

import math

import numpy as np
from _e1_08 import wire_in, wire_out, wires_2d

from phb.figlib import WIDE, figure, style

W = [(2.0, (-0.75, 0.35)), (3.0, (0.45, 0.55)), (-1.0, (0.0, -0.45)), (5.0, (2.55, 0.15))]
PH = np.linspace(0, 2 * math.pi, 4001)
R = 1.35 + 0.18 * np.cos(2 * PH) + 0.08 * np.sin(3 * PH)
C = np.stack([R * np.cos(PH) * 1.05, R * np.sin(PH) * 0.8], axis=1)
mid = 0.5 * (C[1:] + C[:-1])
CIRC = float(sum(wires_2d(W, m) @ s for m, s in zip(mid, np.diff(C, axis=0))))
assert abs(CIRC - 2 * math.pi * 4.0) < 1e-3, CIRC

ALT = ("Four wires seen end on. Three of them lie inside a closed curve C with an arrow counterclockwise: I1 = 2 A "
       "and I2 = 3 A with dots for currents out of the page, and I3 = 1 A with a cross for a current into the page. "
       "The fourth wire, I4 = 5 A out of the page, lies outside the curve.")


@figure("e1-08-enclosed", size=(WIDE, 2.1), alt=ALT)
def enclosed(c):
    c.path(C, color="accent", width=style.CURVE, closed=True)
    for k in (500, 2500):
        d = C[k + 5] - C[k - 5]
        d = d / np.linalg.norm(d)
        c.arrow(C[k] - 0.09 * d, C[k] + 0.09 * d, color="accent", width=style.CURVE)
    c.label(C[3300], "C", pos="below right", color="accent", gap=4)
    labels = [r"I_1 = 2\ \mathrm{A}", r"I_2 = 3\ \mathrm{A}", r"I_3 = 1\ \mathrm{A}", r"I_4 = 5\ \mathrm{A}"]
    pos = ["below", "below", "below", "below"]
    for (i, p), lab, ps in zip(W, labels, pos):
        (wire_out if i > 0 else wire_in)(c, p, r=0.11)
        c.label(p, lab, pos=ps, gap=8)
