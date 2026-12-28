"""M3, Chapter 6, fig:sml-dipole. The charge model of CO2: -epsilon on each O and +2 epsilon on C. (a) The symmetric
stretch, steps (-a, 0, a) along the line: the dipole change, the sum of charge times step, is zero. (b) The antisymmetric stretch (1, c, 1)
with c = -2 mO/mC: the change -2 epsilon a (1 - c) points against the steps of the O atoms, along the line. (c) The
bend, the same steps across the line: the change points across the line, against the steps of the O atoms."""

import numpy as np

import _m3_06 as k
from phb.figlib import FULL, figure, style

C = -2 * k.MO / k.MC
MODE = (1.0, C, 1.0)
Q = (-1.0, 2.0, -1.0)
assert abs(sum(Q)) < 1e-12 and abs(np.dot(Q, (-1, 0, 1))) < 1e-12
assert abs(np.dot(Q, MODE) - (-2 * (1 - C))) < 1e-12 and np.dot(Q, MODE) < 0
CHARGE = (r"-\epsilon", r"+2\epsilon", r"-\epsilon")
ALT = ("Three panels, each a straight molecule O, C, O with the charge minus epsilon on each oxygen and plus two "
       "epsilon on the carbon. (a) The oxygen atoms step outwards; the dipole change is zero. (b) The oxygen atoms "
       "step right and the carbon further left; a thick arrow delta p points left, along the line. (c) The oxygen "
       "atoms step up and the carbon further down; a thick arrow delta p points down, across the line.")


def charges(c, pts, above=()):
    for i, (p, q) in enumerate(zip(pts, CHARGE)):
        c.label((p[0], p[1] + (k.RAD[i] if i in above else -k.RAD[i])), q, pos="above" if i in above else "below",
                gap=2)


@figure("m3-06-dipole", size=(FULL, 1.6), panels=3, share=True, alt=ALT)
def dipole(a, b, c):
    for cv in (a, b, c):
        cv.view(-1.9, 2.6, -1.35, 1.2)
    charges(a, k.molecule(a, shift=(-1, 0, 1)))
    a.label((0.0, -0.95), r"\Delta\mathbf{p} = 0", pos="below", gap=0)
    a.caption = "symmetric stretch"
    charges(b, k.molecule(b, shift=MODE))
    b.arrow((0.8, -1.05), (-0.8, -1.05), color="ink", width=style.VECTOR, label=r"\Delta\mathbf{p}",
            pos="below")
    b.caption = "antisymmetric stretch"
    charges(c, k.molecule(c, shift=MODE, across=True), above=(1,))
    c.arrow((1.95, 0.6), (1.95, -0.8), color="ink", width=style.VECTOR, label=r"\Delta\mathbf{p}", pos="right",
            at=0.5)
    c.caption = "bend"
