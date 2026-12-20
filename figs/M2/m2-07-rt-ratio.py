"""M2, Chapter 7, fig:trw-rt-ratio. The reflection and transmission coefficients against Z2/Z1.

R = (Z1 - Z2)/(Z1 + Z2) and T = 2 Z1/(Z1 + Z2) of eq:trw-coefficients, on a log axis of Z2/Z1 from 0.1 to 10. The
dots mark the join of ex:trw-join (Z2/Z1 = 2: R = -1/3, T = 2/3). The ends of the range give the values of the table
ratios.csv of sims/M2/join: R = 0.818 and T = 1.818 at 0.1, R = -0.818 and T = 0.182 at 10. The free end is the limit
Z2/Z1 -> 0 (R = 1, T = 2), the fixed end the limit Z2/Z1 -> infinity (R = -1).
"""

import numpy as np

from _m2_07 import r_coef, t_coef

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of two curves against the impedance ratio Z2 over Z1 on a log scale from 0.1 to 10. The "
       "transmission coefficient falls from about 1.8 at 0.1 through 1 at a ratio of 1 to about 0.2 at 10. The "
       "reflection coefficient falls from about 0.8 at 0.1 through 0 at a ratio of 1 to about minus 0.8 at 10. Two "
       "dots at a ratio of 2 mark minus one third and two thirds.")


@figure("m2-07-rt-ratio", size=(WIDE, 2.5), alt=ALT)
def rt_ratio(c):
    f = ph.Frame(c, (-1, 1), (-1, 2), box=(0, 0, 3.3, 2.1))
    ticks = [0.1, 0.2, 0.5, 1, 2, 5, 10]
    f.axes("Z_2/Z_1", "", xticks=list(np.log10(ticks)), xticklabels=[str(t) for t in ticks],
           yticks=[-1, 0, 1, 2], xat=-1)
    c.segment(f(-1, 0), f(1, 0), color="muted", width=style.CONSTR)
    lx = np.linspace(-1, 1, 300)
    f.curve((lx, t_coef(1, 10 ** lx)), color="series1", label="\\mathcal{T}", at=0.12, pos="above right")
    f.curve((lx, r_coef(1, 10 ** lx)), color="series2", label="\\mathcal{R}", at=0.12, pos="below left")
    for v, col in ((t_coef(1, 2), "series1"), (r_coef(1, 2), "series2")):
        f.point(np.log10(2), v, color=col)
    c.text(f(-0.95, -0.6), "toward a free end", pos="right")
    c.text(f(0.95, 1.7), "toward a fixed end", pos="left")
