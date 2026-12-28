"""Q2, Chapter 1, fig:wfn-two-way. The density of ex:wfn-two-way, |A e^(ikx) + B e^(-ikx)|^2 with |A|^2 = 1.00 and
|B|^2 = 0.25 million for each metre, and the current divided by the speed, 0.75 million for each metre. Electrons of
10 eV, k = 16.2 per nm.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A density over x in millions for each metre. It swings regularly between 0.25 and 2.25, five times in one "
       "nanometre. A dashed level line at 0.75 is the current divided by the speed.")
K = 16.2009                                                          # 1/nm
assert abs(math.sqrt(2 * 9.1093837139e-31 * 10 * 1.602176634e-19) / 1.054571817e-34 * 1e-9 - K) < 1e-3


@figure("q2-01-two-way", size=(WIDE, 2.2), alt=ALT)
def two_way(c):
    g = ph.Frame(c, (0, 1), (0, 2.5), box=(0, 0, 9.0, 3.0))
    g.axes("x", r"|\Psi|^2", "nm", r"10^6\,m^{-1}", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[0, 1, 2],
           over=(0.05, 0.1))
    g.curve(lambda x: 1.25 + math.cos(2 * K * x), n=601, color="accent", width=style.VECTOR)
    g.curve(lambda x: 0.75, n=2, color="ink", dash="dashed", width=style.VECTOR)
    c.label(g(1, 0.75), "j/v", pos="right", color="ink", gap=4)
