"""F5, Chapter 2, fig:flt-spacing. The gap between neighbouring float64 numbers.

(a) The gap above |x|, Spacing of examples/F5/floats, against |x| on logarithmic axes, from 1e-320 to 1e308. Above
the smallest normal number, 2^-1022, the gap grows in proportion to |x|; below it, among the subnormal numbers, it
stays at 2^-1074, about 4.9e-324. (b) The relative gap, the gap over x, in units of the machine epsilon 2^-52, for x
from 1 to 16 on a logarithmic axis: it falls from 1 to 1/2 across each interval between powers of 2 and jumps back.
"""

import math

from _f5_02 import EPS, spacing

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LX = [-320 + k * 0.25 for k in range(int((308 + 320) / 0.25) + 1)]
LG = [math.log10(spacing(10.0 ** x)) for x in LX]
assert spacing(1.0) == EPS and spacing(0.0) == 2.0 ** -1074 and spacing(1e-310) == 2.0 ** -1074
REL = [(x, spacing(x) / x / EPS) for x in [2 ** (j / 64) for j in range(4 * 64 + 1)]]
assert all(0.5 < r <= 1 for _, r in REL)

ALT = ("(a) A graph with logarithmic scales of the gap between neighbouring numbers, from 10 to the -330 to 10 to "
       "the 300, against the size of the number, from 10 to the -320 to 10 to the 308. The line is flat at about 10 "
       "to the -324 up to a dashed vertical line labelled smallest normal at 10 to the -308, and then rises "
       "straight with slope 1. A dot at size 1 is labelled 2 to the -52. (b) The gap divided by the number, in units "
       "of epsilon, from 0.4 to 1.1, against the number from 1 to 16 on a logarithmic scale. A sawtooth falls from 1 "
       "to one half across each stretch from 1 to 2, 2 to 4, 4 to 8 and 8 to 16, and jumps back to 1 at each power of "
       "2.")


@figure("f5-02-spacing", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def spacing_fig(a, b):
    f = ph.Frame(a, (-330, 318), (-340, 310), box=(0, 0, 2.3, 1.7))
    f.axes("|x|", "\\text{gap}", "", "", xticks=[-300, -150, 0, 150, 300],
           xticklabels=["10^{-300}", "10^{-150}", "1", "10^{150}", "10^{300}"], yticks=[-300, -150, 0, 150, 300],
           yticklabels=["10^{-300}", "10^{-150}", "1", "10^{150}", "10^{300}"], grid=False, xat=-340)
    f.curve((LX, LG), color="accent", width=style.CURVE)
    xn = math.log10(2.0 ** -1022)
    a.segment(f(xn, -335), f(xn, 120), color="ink", width=style.CONSTR, dash="dashed")
    a.text(f(xn, 120), "smallest normal", pos="above right")
    f.point(0, math.log10(EPS), r=1.8)
    a.label(f(0, math.log10(EPS)), "2^{-52}", pos="right")
    a.caption = "gap against size"

    g = ph.Frame(b, (-0.15, 4.15), (0.4, 1.1), box=(0, 0, 2.3, 1.7))
    g.axes("x", "\\text{gap}/(\\epsilon_\\mathrm{m} x)", "", "", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "2", "4", "8", "16"], yticks=[0.5, 0.75, 1.0], yticklabels=["0.5", "0.75", "1"],
           grid=False, xat=0.4)
    for j in range(4):
        piece = [(math.log2(x), r) for x, r in REL if j <= math.log2(x) < j + 1]
        g.curve(([p[0] for p in piece], [p[1] for p in piece]), color="accent", width=style.CURVE)
        b.segment(g(j + 1, 0.5), g(j + 1, 1.0), color="accent", width=style.CONSTR, dash="dotted")
    b.caption = "relative gap"
