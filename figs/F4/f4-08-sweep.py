"""F4, Chapter 8, fig:stl-sweep. The solution S(lam x) from the lower end of the chain, for rising lam.

(a) S(lam L u) up the chain, the height u = x/L up the page, for lam L = 1.0, 1.4458 (accent), 4.0 and 7.6178
(dashed): at the two eigenvalues it ends at zero at the top (asserted). (b) The number of zeros of S(lam L u) inside
0 < u < 1 against lam L from 0 to 40: a staircase that steps up at 1.4458, 7.6178, 18.7218 and 34.7601 (asserted).
"""

import numpy as np
from _f4_08 import S, Z

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(0, 1, 801)
CASES = [(1.0, "ink", "solid"), (Z[0], "accent", "solid"), (4.0, "ink", "solid"), (Z[1], "ink", "dashed")]
assert abs(float(S(Z[0]))) < 1e-9 and abs(float(S(Z[1]))) < 1e-9


def count(lam):
    return sum(1 for z in Z if z < lam)


assert [count(q) for q in (1.4, 1.5, 7.6, 7.7, 18.7, 18.8, 34.7, 34.8, 40)] == [0, 1, 1, 2, 2, 3, 3, 4, 4]
assert round(Z[3], 4) == 34.7601

ALT = ("(a) Four curves up the chain from the lower end to the hook, each starting at 1 at the bottom. For "
       "lambda L = 1 the curve stays to the right of the dotted line at zero and misses zero at the top. The "
       "highlighted curve for 1.4458 ends at zero at the top. The curve for 4 crosses zero inside and ends on "
       "the left. The dashed curve for 7.6178 crosses once and ends at zero at the top. (b) The number of zeros "
       "inside the chain against lambda L from 0 to 40: a staircase, 0 up to 1.45, then 1 up to 7.62, 2 up to "
       "18.72, 3 up to 34.76, and 4 beyond.")


@figure("f4-08-sweep", size=(FULL, 2.2), panels=2, ratios=(1.4, 2.6), share=False, alt=ALT)
def sweep(a, b):
    f = ph.Frame(a, (-0.7, 1.1), (0, 1), box=(0, 0, 1.3, 1.6))
    f.axes("X", "x/L", "", "", xticks=[-0.5, 0, 0.5, 1], yticks=[0, 0.5, 1], grid=False, yat=-0.7)
    a.path([f(-0.7, 1), f(1.1, 1)], color="muted", width=style.CTRL, dash="dotted")
    a.path([f(0, 0), f(0, 1)], color="muted", width=style.CTRL, dash="dotted")
    for lam, color, dash in CASES:
        f.curve((S(lam * U), U), color=color, width=style.CURVE if color == "accent" else style.VECTOR, dash=dash)
    a.label(f(float(S(1.0)), 1), "1", pos="above", size="small", gap=2)
    a.label(f(float(S(4.0)), 1), "4", pos="above", size="small", gap=2)
    a.caption = "the solution"

    g = ph.Frame(b, (0, 40), (0, 4.6), box=(0, 0, 2.6, 1.6))
    g.axes("\\lambda L", "", "", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 1, 2, 3, 4], grid=False)
    b.text(g(0, 4.6) + (0, 0.25), "zeros", pos="right", size="small", gap=4)
    edges = [0.0] + [z for z in Z if z < 40] + [40.0]
    for i in range(len(edges) - 1):
        b.path([g(edges[i], i), g(edges[i + 1], i)], color="accent", width=style.CURVE)
        if i > 0:
            b.path([g(edges[i], i - 1), g(edges[i], i)], color="accent", width=style.CTRL, dash="dotted")
    b.caption = "the count of zeros"
