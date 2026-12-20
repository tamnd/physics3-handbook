"""M2, Chapter 7, fig:trw-energy-fractions. The fractions of the power reflected and transmitted at a join.

R^2 and (Z2/Z1) T^2 = 4 Z1 Z2/(Z1 + Z2)^2 against Z2/Z1 on a log axis; at each ratio they add to 1 (eq:trw-energy).
The curves are the same for Z2/Z1 and Z1/Z2, so a join reflects the same fraction of the power from each side. The
dots mark ex:trw-join (Z2/Z1 = 2: 1/9 and 8/9, as sims/M2/join finds: 0.111111 and 0.888889).
"""

import numpy as np

from _m2_07 import energy_in, r_coef

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of two curves against the impedance ratio on a log scale from 0.1 to 10. The transmitted fraction "
       "is 1 at a ratio of 1 and falls to about 0.33 at both ends of the range, in the same way to the left and to "
       "the right. The reflected fraction is 0 at a ratio of 1 and rises to about 0.67 at both ends. At each ratio "
       "the two add to 1. Dots at a ratio of 2 mark one ninth and eight ninths.")


@figure("m2-07-energy-fractions", size=(WIDE, 2.4), alt=ALT)
def fractions(c):
    f = ph.Frame(c, (-1, 1), (0, 1), box=(0, 0, 3.3, 2.0))
    ticks = [0.1, 0.2, 0.5, 1, 2, 5, 10]
    f.axes("Z_2/Z_1", "", xticks=list(np.log10(ticks)), xticklabels=[str(t) for t in ticks],
           yticks=[0, 0.5, 1])
    lx = np.linspace(-1, 1, 300)
    f.curve((lx, energy_in(1, 10 ** lx)), color="series1", label="(Z_2/Z_1)\\,\\mathcal{T}^2", at=0.5,
            pos="above")
    f.curve((lx, r_coef(1, 10 ** lx) ** 2), color="series2", label="\\mathcal{R}^2", at=0.03, pos="above right")
    f.point(np.log10(2), energy_in(1, 2), color="series1")
    f.point(np.log10(2), r_coef(1, 2) ** 2, color="series2")
    c.segment(f(-1, 1), f(1, 1), color="muted", width=style.CONSTR, dash="dashed")
