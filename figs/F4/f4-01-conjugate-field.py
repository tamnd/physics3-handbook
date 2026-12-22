"""F4, Chapter 1, fig:anf-conjugate-field. The field from the derivative of the complex potential.

At the point P of ex:anf-line-pair, Phi'(P) = K(-20 - 15i) per metre with K = lambda/(2 pi eps0) (dphi of _f4_01;
asserted). The arrows, in units of K per metre: Phi' (ink), its conjugate K(-20 + 15i), the mirror image in the real
axis (dashed helper), and E_x + i E_y = -conj(Phi') = K(20 - 15i) (accent), the conjugate turned half round. The
length of E is 25 K per metre, 898.76 V/m (asserted).
"""

import numpy as np
from _f4_01 import K, P, dphi, zaxes

from phb.figlib import HALF, figure, style

D = dphi(P) / K
assert abs(D - (-20 - 15j)) < 1e-9 and round(25 * K, 2) == 898.76

ALT = ("A plane of complex numbers, with ticks at minus 20 and 20 across and minus 15 and 15 up. An arrow from the "
       "origin to the lower left, to minus 20 minus 15i, is Phi prime. Its mirror image in the real axis, to minus "
       "20 plus 15i, is Phi prime bar, joined to it by a dashed vertical line. A coloured arrow to the lower right, "
       "to 20 minus 15i, is the field E, the opposite of the mirror image.")


@figure("f4-01-conjugate-field", size=(HALF, 2.0), alt=ALT)
def conjugate_field(c):
    c.view(-27, 27, -21, 21)
    zaxes(c, -25, 25, -19, 19, xticks=[-20, 20], yticks=[-15, 15],
          names=("\\operatorname{Re}", "\\operatorname{Im}"), zero="")
    c.helper((D.real, D.imag), (D.real, -D.imag))
    c.arrow((0, 0), (D.real, D.imag), color="ink", width=style.VECTOR, label="\\Phi'", pos="below left")
    c.arrow((0, 0), (D.real, -D.imag), color="ink", width=style.VECTOR, label="\\overline{\\Phi'}",
            pos="above left")
    c.arrow((0, 0), (-D.real, D.imag), color="accent", width=style.CURVE, label="\\mathbf{E}", pos="below right")
