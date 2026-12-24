"""F2, Chapter 13, fig:rpt-uu. How well a standard deviation knows itself: the relative standard deviation of s
for n readings from a normal law.

The solid curve is the exact value sqrt(1 - c4^2)/c4, the dashed curve the approximation 1/sqrt(2(n - 1)) of
eq:rpt-uu, and the dots the values of GUM Table E.1. The axis of n is logarithmic, from 2 to 100.
"""

import math

from _f2_13 import UU, UU_GUM, UU_N, rel_u_s

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert all(abs(a - b) < 0.0051 for a, b in zip(UU, UU_GUM))
assert f"{UU[0]:.2f}" == "0.76" and f"{UU[4]:.2f}" == "0.24"

ALT = ("Two falling curves of the relative standard deviation of s against the number of readings n, on a "
       "logarithmic axis marked 2, 5, 10, 20, 50 and 100, with the vertical axis from 0 to 0.8. The solid curve "
       "labelled exact starts near 0.76 at n = 2 and falls to about 0.07 at n = 100. The dashed curve labelled 1 "
       "over the square root of 2 times n minus 1 starts at 0.71 and lies a little below the solid curve. Eight dots, "
       "labelled GUM, sit on the solid curve at n = 2, 3, 4, 5, 10, 20, 30 and 50.")


@figure("f2-13-uu", size=(FULL, 2.3), aspect="auto", alt=ALT)
def uu(c):
    lo, hi = math.log10(2), 2.0
    f = ph.Frame(c, (lo, hi), (0, 0.8), box=(0, 0, 4.2, 1.9))
    xs = (2, 5, 10, 20, 50, 100)
    f.axes(r"n", r"\sigma(s)/\langle s \rangle", "", "", xticks=[math.log10(n) for n in xs],
           xticklabels=[str(n) for n in xs], yticks=(0, 0.2, 0.4, 0.6, 0.8), grid=False, over=0.1)
    f.curve(lambda x: rel_u_s(10 ** x), lo, hi, color="accent", width=style.CURVE, n=300)
    f.curve(lambda x: 1 / math.sqrt(2 * (10 ** x - 1)), lo, hi, color="muted", width=style.CURVE, dash="dashed",
            n=300)
    for n, v in zip(UU_N, UU_GUM):
        f.point(math.log10(n), v, color="ink", r=1.8)
    c.label(f(0.62, rel_u_s(10 ** 0.62)), r"\text{exact}", pos="above right", color="accent")
    c.label(f(1.15, 1 / math.sqrt(2 * (10 ** 1.15 - 1))), r"1/\sqrt{2(n-1)}", pos="below left", gap=3)
    c.label(f(math.log10(50), UU_GUM[-1]), r"\text{GUM}", pos="above right")
