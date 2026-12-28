"""F6, Chapter 1, fig:prb-tail-vs-b. The probability of 12 or more counts against the expected background b.

P(k >= 12 | b) for b from 2 to 6.5 on a logarithmic axis. The dot is the sideband estimate b = 4.2, with its band of
one standard uncertainty, 1.12; the hollow dots are the estimates from other sidebands, 2.25 and 4.5.
"""
import math

import numpy as np
from _f6_01 import B, U_B, logticks, tail

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert round(tail(12, B - U_B), 7) == 0.0000904 and round(tail(12, B + U_B), 4) == 0.0087
assert tail(12, 2) > 1e-6
assert round(tail(12, 2.25), 9) == 4.466e-6 and round(tail(12, 4.5), 4) == 0.0024

ALT = ("A graph of the probability of 12 or more counts on a logarithmic axis, from one in a million to 0.1, against "
       "the expected background, from 2 to 6.5. The curve rises steeply from left to right. A shaded band from "
       "3.1 to 5.3 surrounds a dot at 4.2, near 0.0014. Two hollow dots sit on the curve at 2.25, near 0.0000045, "
       "and at 4.5, near 0.0024.")


@figure("f6-01-tail-vs-b", size=(FULL, 2.3), aspect="auto", alt=ALT)
def tailb(c):
    f = ph.Frame(c, (2, 6.5), (-6, -1), box=(0, 0, 4.6, 1.8))
    f.axes("b", "P(k \\ge 12 \\mid b)", "", "", xticks=[2, 3, 4, 5, 6], yticks=[], grid=False, over=0.1)
    logticks(c, f, (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1), "y")
    lo, hi = B - U_B, B + U_B
    c.region([f(lo, -6), f(hi, -6), f(hi, -1), f(lo, -1)], color="accent", k=0.88)
    xs = np.linspace(2, 6.5, 181)
    f.curve((list(xs), [math.log10(tail(12, x)) for x in xs]), color="accent")
    f.point(B, math.log10(tail(12, B)), r=2.1, color="accent")
    for x in (2.25, 4.5):
        f.point(x, math.log10(tail(12, x)), r=2.1, color="ink", hollow=True)
