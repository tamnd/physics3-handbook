"""F4, Chapter 8, fig:stl-rayleigh (still of interactive/stl-rayleigh). The Rayleigh quotient of the hanging chain for
the trials Y = (1 - u)(1 + a u).

rayleigh(a) of _f4_08 in units of 1/L. (a) Mode 1, chain(1, u) (accent), and the trials for a = 0 (dashed) and a = 1
(dotted), all 1 at the lower end, the height up the page. (b) RL against a from -1 to 2 (accent): 1.66667 at -1,
1.5 at 0, 1.875 at 1, 2.29167 at 2 (asserted), never below lam1 L = 1.4458 (dashed line), least 1.44603 at a = -0.39
(asserted in _f4_08, dot). The moving figure starts at a = 0.
"""

import numpy as np
from _f4_08 import A_BEST, R_BEST, Z, chain, rayleigh

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(0, 1, 801)
A = np.linspace(-1, 2, 301)
R = np.array([rayleigh(a) for a in A])
assert [round(rayleigh(a), 5) for a in (-1, 0, 1, 2)] == [1.66667, 1.5, 1.875, 2.29167]
assert min(R) > Z[0]

ALT = ("(a) Three curves up a chain from the lower end, where each is 1, to the hook, where each is 0, with the "
       "height up the page: the first mode highlighted, bowed toward the axis; the dashed straight line for a = 0; "
       "the dotted curve for a = 1, which stays out near the bottom and bends in only near the hook. (b) The "
       "quotient R L against a from minus 1 to 2, a highlighted bowl: 1.67 at minus 1, 1.5 at 0, 1.875 at 1 and "
       "2.29 at 2. Its lowest point, 1.44603 at a = minus 0.39, sits a little above a dashed level line at 1.4458.")


@figure("f4-08-rayleigh", size=(FULL, 2.0), panels=2, ratios=(1.5, 2.5), share=False, alt=ALT)
def rayleigh_fig(a, b):
    f = ph.Frame(a, (0, 1.15), (0, 1), box=(0, 0, 1.4, 1.5))
    f.axes("Y", "x/L", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False)
    f.curve((1 - U, U), color="ink", width=style.VECTOR, dash="dashed")
    f.curve(((1 - U) * (1 + U), U), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((chain(1, U), U), color="accent", width=style.CURVE)
    for v, dash, name in ((0.95, "dashed", "a = 0"), (0.83, "dotted", "a = 1")):
        f.curve(([0.6, 0.76], [v, v]), color="ink", width=style.VECTOR, dash=dash)
        a.label(f(0.76, v), name, pos="right", size="small", gap=3)
    a.caption = "the trials"

    g = ph.Frame(b, (-1, 2), (1.4, 2.35), box=(0, 0, 2.5, 1.5))
    g.axes("a", "RL", "", "", xticks=[-1, 0, 1, 2], yticks=[1.5, 2.0], grid=False)
    b.path([g(-1, Z[0]), g(2, Z[0])], color="ink", width=style.VECTOR, dash="dashed")
    g.curve((A, R), color="accent", width=style.CURVE)
    g.point(A_BEST, R_BEST, r=2.0)
    b.label(g(2, Z[0]), "1.4458", pos="above left", size="small", gap=2)
    b.label(g(A_BEST, R_BEST), "1.44603", pos="above", size="small", gap=5)
    b.caption = "the quotient"
