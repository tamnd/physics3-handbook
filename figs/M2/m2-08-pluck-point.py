"""M2, Chapter 8, fig:stw-pluck-point. |b_n|/h for n = 1..12 for a pluck at d = L/2, L/4 and L/5, from
eq:stw-pluck-coefficients; open circles at the missing modes (n d/L a whole number)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import pluck_b

ALT = ("Three bar charts of the size of the first 12 coefficients. For a pluck at the middle the first bar is 0.81 "
       "and the even modes are missing, marked by open circles. For a pluck at a quarter the first bar is lower, "
       "0.76, the second harmonic is strong, and the modes 4, 8 and 12 are missing. For a pluck at a fifth the first "
       "bar is 0.74, the harmonics 2 to 4 are stronger still, and the modes 5 and 10 are missing.")

CASES = ((0.5, "d = L/2"), (0.25, "d = L/4"), (0.2, "d = L/5"))


@figure("m2-08-pluck-point", size=(FULL, 2.0), panels=3, cols=3, alt=ALT)
def pluck_point(*cs):
    n = np.arange(1, 13)
    for c, (d, cap) in zip(cs, CASES):
        fr = ph.Frame(c, (0, 12.8), (0, 0.9), box=(0, 0, 2.6, 1.9))
        fr.axes("n", "|b_n|/h", xticks=[1, 4, 8, 12], yticks=[0, 0.4, 0.8])
        b = np.abs(pluck_b(n, d))
        for k, v in zip(n, b):
            if v < 1e-9:
                fr.point(k, 0, hollow=True, r=2.0)
            else:
                c.polygon([fr(k - 0.3, 0), fr(k + 0.3, 0), fr(k + 0.3, v), fr(k - 0.3, v)], fill="accent", color=None)
        assert all((b[k - 1] < 1e-9) == (abs(k * d - round(k * d)) < 1e-9) for k in n)
        c.caption = f"${cap}$"
