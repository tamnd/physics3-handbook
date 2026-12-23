"""F4, Chapter 8, fig:stl-chain-series. The series S(z) = sum (-z)^k/(k!)^2 of the modes of the hanging chain.

(a) S from z = 0 to 22 (accent) with its zeros 1.4458, 7.6178, 18.7218 (asserted in _f4_08, dots), and the partial
sums of 2, 4 and 8 terms (dashed), each drawn until it leaves the range -0.6 < y < 1.1. (b) The sizes of the terms
z^k/(k!)^2 at z = 1.5 for k = 0 to 6: 1, 1.5, 0.5625, 0.09375, 0.00879, ... (asserted).
"""

import math

import numpy as np
from _f4_08 import S, Z

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ZS = np.linspace(0, 22, 2201)
LO, HI = -0.6, 1.1
TERMS = [1.5 ** k / math.factorial(k) ** 2 for k in range(7)]
assert [round(t, 5) for t in TERMS[:5]] == [1.0, 1.5, 0.5625, 0.09375, 0.00879]


def partial(z, count):
    return sum((-z) ** k / math.factorial(k) ** 2 for k in range(count))


ALT = ("(a) A highlighted curve S of z for z from 0 to 22: it starts at 1, falls through zero at 1.4458, dips "
       "below, rises through zero at 7.6178 and again falls through zero at 18.7218, with the swings slowly growing "
       "smaller; dots mark the three zeros. Three dashed curves, the sums of the first 2, 4 and 8 terms, follow it "
       "from z = 0 and then run off the graph, the longer sums later. (b) Bars for the size of the terms of the "
       "series at z = 1.5, for k from 0 to 6: 1, 1.5, 0.56, 0.09 and then too small to see.")


@figure("f4-08-chain-series", size=(FULL, 2.0), panels=2, ratios=(2.7, 1.3), share=False, alt=ALT)
def chain_series(a, b):
    f = ph.Frame(a, (0, 22), (LO - 0.25, HI), box=(0, 0, 2.7, 1.5))
    f.axes("z", "S", "", "", xticks=[0, 5, 10, 15, 20], yticks=[-0.5, 0, 0.5, 1], grid=False)
    a.path([f(0, 0), f(22, 0)], color="muted", width=style.CTRL, dash="dotted")
    for count, pos in ((2, "left"), (4, "right"), (8, "right")):
        y = partial(ZS, count)
        out = np.nonzero((y < LO) | (y > HI))[0]
        end = int(out[0]) if len(out) else len(ZS)
        f.curve((ZS[:end], y[:end]), color="ink", width=style.VECTOR, dash="dashed")
        a.label(f(ZS[end - 1], y[end - 1]), f"{count}", pos=pos, size="small", gap=3)
    f.curve((ZS, S(ZS)), color="accent", width=style.CURVE)
    for z in Z[:3]:
        f.point(z, 0, r=2.0)
    a.caption = "the series"

    g = ph.Frame(b, (-0.6, 6.6), (0, 1.6), box=(0, 0, 1.3, 1.5))
    g.axes("k", "", "", "", xticks=range(7), yticks=[0, 0.5, 1, 1.5], grid=False)
    for k, t in enumerate(TERMS):
        b.polygon([g(k - 0.3, 0), g(k + 0.3, 0), g(k + 0.3, t), g(k - 0.3, t)], fill="accent", color="accent",
                  width=style.CTRL)
    b.caption = "the terms at $z = 1.5$"
