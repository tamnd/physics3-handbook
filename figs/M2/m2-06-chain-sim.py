"""M2, Chapter 6, fig:weq-chain-sim. The modes of a chain of N beads tend to the modes of a string.

The values are the output of the simulation sims/M2/chain (out/limit.csv): for a chain of N beads with fixed ends,
the angular frequency of mode 1 and of mode 3 divided by the value n pi v / L of the string of the same length
L = (N + 1) a, mass and tension. The dots are the computed modes for N = 3, 5, 10, 20, 50, 100 and 200; the dashed
lines are the series 1 - (n pi/(N + 1))^2/24 of sec:weq-continuum. Mode 1 is within 0.34 percent of the string at
N = 10 (0.99660); mode 3 at N = 10 is 3.0 percent low (0.96969).
"""

import math
import os

from _m2_06 import S1, S2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the frequency of a mode of a chain of beads, divided by the frequency of the same mode of a "
       "string, against the number of beads from 3 to 200 on a logarithmic scale. Two rows of dots, for mode 1 and "
       "mode 3, rise toward 1. Mode 1 starts at 0.97 and mode 3 at 0.78. Dashed curves of a simple formula pass "
       "close to the dots and meet them for many beads.")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M2", "chain", "out")


@figure("m2-06-chain-sim", size=(FULL * 0.8, 2.4), alt=ALT)
def chain_sim(c):
    t = ph.read_table(os.path.join(OUT, "limit.csv"))
    f = ph.Frame(c, (math.log10(2.5), math.log10(250)), (0.75, 1.03), box=(0, 0, 3.5, 2.3))
    f.axes("N", "\\omega_n L/(n\\pi v)", xticks=[math.log10(v) for v in (3, 10, 30, 100)],
           xticklabels=("3", "10", "30", "100"), yticks=(0.8, 0.9, 1.0), yticklabels=("0.8", "0.9", "1"),
           over=0.2)
    c.segment(f(math.log10(2.5), 1.0), f(math.log10(250), 1.0), color="muted", width=style.CONSTR, dash="dashed")
    for n, col, key, lab, pos in ((1, S1, "ratio_1", "n = 1", "below right"), (3, S2, "ratio_3", "n = 3", "right")):
        f.curve(lambda lx, n=n: 1 - (n * math.pi / (10 ** lx + 1)) ** 2 / 24, math.log10(3), math.log10(200),
                color=col, width=style.CONSTR, dash="dashed")
        for nb, r in zip(t["n_beads"], t[key]):
            f.point(math.log10(nb), r, color=col, r=2.2)
        x0 = math.log10(3)
        c.label(f(x0, t[key][0]), lab, pos=pos, color=col, gap=4)
