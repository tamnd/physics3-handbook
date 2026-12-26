"""F4, Chapter 10, fig:bsl-zeros. The zeros j_{n,k} of J_0 to J_3, and the gaps between them.

(a) The zeros below 17 of J_0 (accent, on the lowest line), J_1, J_2 and J_3 as dots on four lines, one above the
other, labelled with their order at the left. Each zero of J_{n+1} lies between two of J_n (asserted for the four
lines). (b) The gaps j_{n,k+1} - j_{n,k} of J_0 (accent dots) and J_1 (ink dots) for k = 1 to 8, against k, with
the line pi dashed: J_0 starts at 3.1153 and grows, J_1 starts at 3.1839 and shrinks (asserted).
"""

import math

import numpy as np
from _f4_10 import _zeros

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z = {n: [z for z in _zeros(n, 9) if z < 17] for n in range(4)}
for n in range(3):
    lo = [0.0] + _zeros(n, 9)
    for z in Z[n + 1]:
        assert any(a < z < b for a, b in zip(lo, lo[1:])), (n, z)
G = {n: np.diff(_zeros(n, 9)) for n in (0, 1)}
assert round(G[0][0], 4) == 3.1153 and round(G[1][0], 4) == 3.1839
assert all(np.diff(G[0]) > 0) and all(np.diff(G[1]) < 0)

ALT = ("(a) Four horizontal lines, labelled 0 to 3 from the bottom, with dots at the zeros of J0 to J3 below 17; the "
       "dots of J0 are highlighted. Each line starts later than the one below it, and its dots sit between the dots "
       "of the line below. (b) The gaps between successive zeros against their number from 1 to 8: the "
       "highlighted gaps of J0 rise from 3.115 and the gaps of J1 fall from 3.184, both closing in on a dashed line "
       "at pi.")


@figure("f4-10-zeros", size=(FULL, 1.8), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def zeros(a, b):
    f = ph.Frame(a, (0, 17), (-0.5, 3.6), box=(0, 0, 3.0, 1.6))
    f.axes("x", "n", "", "", xticks=[0, 5, 10, 15], yticks=[0, 1, 2, 3], grid=False, xat=-0.5)
    for n in range(4):
        col = "accent" if n == 0 else "ink"
        a.path([f(0, n), f(17, n)], color="light", width=style.GRID)
        for z in Z[n]:
            f.point(z, n, color=col, r=1.8)
    a.caption = "the zeros of $J_0$ to $J_3$"

    g = ph.Frame(b, (0.5, 8.5), (3.10, 3.20), box=(0, 0, 2.4, 1.6))
    g.axes("k", "", "", "", xticks=[1, 4, 8], yticks=[3.10, 3.15, 3.20], grid=False)
    b.path([g(0.5, math.pi), g(8.5, math.pi)], color="muted", width=style.CTRL, dash="dashed")
    b.label(g(8.5, math.pi), "\\pi", pos="right", size="small", gap=3)
    for n, col in ((0, "accent"), (1, "ink")):
        for k, d in enumerate(G[n], start=1):
            g.point(k, float(d), color=col, r=1.6)
    b.label(g(1, float(G[0][0])), "J_0", pos="right", size="small", gap=3, color="accent")
    b.label(g(1, float(G[1][0])), "J_1", pos="right", size="small", gap=3)
    b.caption = "the gaps"
