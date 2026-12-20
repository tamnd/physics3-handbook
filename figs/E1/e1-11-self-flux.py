"""E1, Chapter 11, fig:lac-self-flux. A short coil cut along its axis, with the field lines of its own current.

The coil has 8 turns of radius a = 1 from z = -1.4 to z = 1.4. The lines are the curves of constant flux function
psi = r A_phi, summed over the 8 loops with the elliptic integrals (_e1_11.coil_psi). The lines start at equal steps
of r across the middle of the coil, r = 0.2, 0.4, 0.6 and 0.8, as in a drawing in the plane. Every line that goes
through the coil closes outside it: the flux of the coil through its own turns grows with its current.
"""

import numpy as np
from _e1_11 import coil_psi, psi_lines, wire_cut

from phb.figlib import WIDE, figure

A = 1.0
ZS = np.linspace(-1.4, 1.4, 8)
BOX = (-3.2, 3.2, -2.1, 2.1)
LEVELS = [float(coil_psi(A, ZS, r, 0.0)) for r in (0.2, 0.4, 0.6, 0.8)]
assert all(p < q for p, q in zip(LEVELS[:-1], LEVELS[1:]))       # psi grows from the axis to the wires

ALT = ("A coil of eight turns cut along its axis. The wires on the top row carry current toward you, drawn as dots, "
       "and those on the bottom row carry it away, drawn as crosses. Field lines run through the coil from left to "
       "right, close together inside, and spread out and loop back outside, from the right end to the left end.")


def psi(x, y):
    return coil_psi(A, ZS, np.abs(y), x)


@figure("e1-11-self-flux", size=(WIDE, 2.6), alt=ALT)
def self_flux(c):
    c.view(*BOX)
    psi_lines(c, psi, BOX, LEVELS, n=200, arrow_x=0.0, axis_r=A)
    c.segment((BOX[0], 0), (BOX[1], 0), color="muted", width=0.4, dash="dashed")
    for z in ZS:
        wire_cut(c, (z, A), out=True)
        wire_cut(c, (z, -A), out=False)
    c.label((ZS[-1] + 0.15, A), "I", pos="above right")
    c.label((2.6, 1.55), r"\mathbf{B}", pos="above", color="accent")
