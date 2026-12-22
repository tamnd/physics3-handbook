"""F3, Chapter 11, fig:eig-co2-modes. The modes of a straight CO2 molecule, @eq:eig-co2.

Masses mO = 15.995 u and mC = 12.000 u; springs k between C and each O and k' = 0.090 k between the two O atoms.
The modes on the line, from the eigenvectors of K a = omega^2 M a (asserted): (a) the zero mode (1, 1, 1), omega = 0;
(b) the symmetric stretch (1, 0, -1), drawn as (-1, 0, 1), outwards; (c) the antisymmetric stretch (1, -2 mO/mC, 1) = (1, -2.666, 1). The fourth
panel (d) is the bend, a motion across the line: the O atoms move one way and C the other way, 2 mO/mC as far, so that
the centre of mass stays still. Arrows are drawn to scale, 0.3 units for a shift of 1 (the C arrow of (c) is 0.8 long); along the line they are
drawn above the atoms, centred on them.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MO, MC = 15.995, 12.000
K, KP = 1.0, 0.090
KM = np.array([[K + KP, -K, -KP], [-K, 2 * K, -K], [-KP, -K, K + KP]])
MM = np.array([MO, MC, MO])
s = 1 / np.sqrt(MM)
LAM, V = np.linalg.eigh(s[:, None] * KM * s[None, :])
A = s[:, None] * V
SH = [A[:, i] / A[0, i] for i in range(3)]
assert abs(LAM[0]) < 1e-12 and np.allclose(SH[0], (1, 1, 1))
assert np.allclose(SH[1], (1, 0, -1))
assert np.allclose(SH[2], (1, -2 * MO / MC, 1)) and round(2 * MO / MC, 3) == 2.666
for sh in SH:
    assert abs(MM @ sh) < 1e-9 or np.allclose(sh, (1, 1, 1))
BEND = np.array([1.0, -2 * MO / MC, 1.0])
assert abs(MM @ BEND) < 1e-9
SC = 0.3
XS = (-1.2, 0.0, 1.2)
RAD = (0.27, 0.22, 0.27)

ALT = ("Four panels, each a straight molecule of three atoms, O, C and O, joined by bonds. (a) Three equal arrows "
       "to the right: the zero mode, the whole molecule slides. (b) The two oxygen atoms have arrows pointing "
       "outwards and the carbon none: the symmetric stretch. (c) The two oxygen atoms have short arrows to the right "
       "and the carbon a long arrow to the left: the antisymmetric stretch. (d) The two oxygen atoms have short "
       "arrows up and the carbon a long arrow down: the bend.")


def molecule(c, shift, across=False):
    for i in (0, 1):
        c.path([(XS[i] + RAD[i], 0), (XS[i + 1] - RAD[i + 1], 0)], color="ink", width=style.VECTOR)
    for i, x in enumerate(XS):
        ph.ball(c, (x, 0), r=RAD[i], label=r"\mathrm{O}" if i != 1 else r"\mathrm{C}", fill="muted", k=0.85)
        d = SC * shift[i]
        if abs(d) > 1e-9:
            if across:
                p = np.array([x, np.sign(d) * RAD[i]])
                c.arrow(p, p + (0, d), color="accent", width=style.CURVE)
            else:
                p = np.array([x - d / 2, 0.45])
                c.arrow(p, p + (d, 0), color="accent", width=style.CURVE)
    c.view(-1.9, 1.9, -1.0, 1.0)


@figure("f3-11-co2-modes", size=(FULL, 2.4), panels=4, cols=2, alt=ALT)
def co2_modes(a, b, c, d):
    molecule(a, SH[0])
    a.caption = "the zero mode"
    molecule(b, -SH[1])
    b.caption = "the symmetric stretch"
    molecule(c, SH[2])
    c.caption = "the antisymmetric stretch"
    molecule(d, BEND, across=True)
    d.caption = "the bend"
