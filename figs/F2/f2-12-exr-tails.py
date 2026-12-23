"""F2, Chapter 12, fig:sys-exr-tails. How often two measurements of a constant disagree by more than z.

Bailey's Table I [@bailey2017, p. 5]: the fraction of the 9098 pairs of 320 measurements of seven constants whose
z_ij exceeds z = 1, 2, 3, 5 and 10, against the chance 2(1 - Phi(z)) of a normal law, on a scale of powers of ten.
"""

import math

from _f2_12 import BL_P, BL_Z

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NZ = [0.1 * k for k in range(0, 101)]
NL = [math.log10(math.erfc(z / math.sqrt(2))) for z in NZ]
assert -23 < min(NL) < -22 and all(-2 < math.log10(p) < 0 for p in BL_P)

ALT = ("A plot of the chance of a disagreement larger than z against z from 0 to 10, on a scale of powers of ten from "
       "10 to the minus 24 up to 1. Five dots, labelled constants, lie at 0.42, 0.22, 0.14, 0.078 and 0.029 for z "
       "equal to 1, 2, 3, 5 and 10; they fall slowly. A curve labelled normal starts at 1 and falls to 10 to the "
       "minus 23 at z equal to 10.")


@figure("f2-12-exr-tails", size=(FULL, 2.7), aspect="auto", alt=ALT)
def exr_tails(c):
    f = ph.Frame(c, (0, 10.5), (-24, 0), box=(0, 0, 3.6, 2.2))
    f.axes("z", r"P(z_{ij} > z)", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(-24, -20, -16, -12, -8, -4, 0),
           yticklabels=[f"10^{{{k}}}" if k else "1" for k in (-24, -20, -16, -12, -8, -4, 0)], grid=False, over=0.1)
    c.curve([f(z, y) for z, y in zip(NZ, NL)], color="ink", width=style.CTRL)
    for z, p in zip(BL_Z, BL_P):
        f.point(z, math.log10(p), color="accent", r=1.8)
    c.label(f(6.5, -1.2), r"\text{constants}", pos="above", size="small")
    c.label(f(6.0, -10.0), r"\text{normal}", pos="left", size="small")
