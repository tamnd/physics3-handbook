"""E1, Chapter 11, fig:lac-coaxial. The coils of ex:lac-coaxial, cut along their axis: a long solenoid 1 of N_1 turns
over the length l, and a short coil 2 of N_2 turns and radius r_2 at its middle. Inside the long coil, far from its
ends, the field of coil 1 is uniform and along the axis, so all of it that falls inside r_2 passes through coil 2."""

import numpy as np
from _e1_11 import wire_cut

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

R1, R2, HALF = 0.9, 0.32, 2.6
Z1 = np.linspace(-HALF, HALF, 21)
Z2 = np.linspace(-0.3, 0.3, 4)

ALT = ("A long coil cut along its axis, with a row of wire cuts on top and on the bottom, and a short coil of small "
       "radius at its middle. Straight field lines with arrows run along the axis inside the long coil, and some pass "
       "through the short coil. The length of the long coil is l and the radius of the short coil is r 2.")


@figure("e1-11-coaxial", size=(WIDE, 1.9), alt=ALT)
def coaxial(c):
    for y in (-0.55, -0.1, 0.1, 0.55):
        c.segment((-HALF + 0.2, y), (HALF - 0.2, y), color="accent", width=style.VECTOR)
        c.arrow((1.4, y), (1.6, y), color="accent")
    for z in Z1:
        wire_cut(c, (z, R1), out=True)
        wire_cut(c, (z, -R1), out=False)
    for z in Z2:
        wire_cut(c, (z, R2), out=None, r=0.07)
        wire_cut(c, (z, -R2), out=None, r=0.07)
    c.label((HALF, R1), "N_1", pos="right")
    c.label((-1.5, 0.55), r"\mathbf{B}_1", pos="above", color="accent")
    ph.dimension(c, (-HALF, -R1 - 0.35), (HALF, -R1 - 0.35), r"\ell")
    ph.dimension(c, (-0.75, 0), (-0.75, R2), "r_2")
    c.label((0.32, -R2), "N_2", pos="below right")
