"""E1, Chapter 11, fig:lac-mutual. Two coils on one axis, cut along it. Coil 1 (left, 6 turns of radius 1) carries the
current I_1; coil 2 (right, 5 turns of radius 0.7) carries none. The field lines of coil 1 come from its flux function
(_e1_11.coil_psi). Some of them pass through coil 2: that flux, Phi_21, is proportional to I_1."""

import numpy as np
from _e1_11 import coil_psi, psi_lines, wire_cut

from phb.figlib import WIDE, figure

A1, A2 = 1.0, 0.7
Z1 = np.linspace(-2.6, -1.4, 6)
Z2 = np.linspace(-0.9, 0.0, 5)
BOX = (-4.6, 1.6, -2.2, 2.2)
LEVELS = [float(coil_psi(A1, Z1, r, -2.0)) for r in (0.12, 0.22, 0.5, 0.65)]
# the two inner lines go through coil 2, the outer ones pass outside it
THROUGH = [float(coil_psi(A1, Z1, A2, z)) for z in Z2]
assert LEVELS[1] < min(THROUGH) and LEVELS[2] > max(THROUGH)

ALT = ("Two coils on one axis, cut along it. The left coil, coil 1, carries a current I 1 and its field lines run "
       "through it from left to right. Some of the lines spread out and pass through the right coil, coil 2, which "
       "carries no current, before they loop back. The others loop back outside coil 2.")


def psi(x, y):
    return coil_psi(A1, Z1, np.abs(y), x)


@figure("e1-11-mutual", size=(WIDE, 2.4), alt=ALT)
def mutual(c):
    c.view(*BOX)
    psi_lines(c, psi, BOX, LEVELS, n=220, arrow_x=-2.0, axis_r=A1)
    c.segment((BOX[0], 0), (BOX[1], 0), color="muted", width=0.4, dash="dashed")
    for z in Z1:
        wire_cut(c, (z, A1), out=True)
        wire_cut(c, (z, -A1), out=False)
    for z in Z2:
        wire_cut(c, (z, A2), out=None)
        wire_cut(c, (z, -A2), out=None)
    c.label((Z1[-1] + 0.1, A1), "I_1", pos="above right")
    c.text((Z1.mean(), -A1 - 0.25), "coil 1", pos="below", size="small")
    c.text((Z2[-1] + 0.12, -A2), "coil 2", pos="right", size="small")
