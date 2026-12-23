"""F2, Chapter 11, fig:mcp-exr-lcg. Pairs of successive random numbers from a small rule and from MT19937
(exr:mcp-lcg).

(a) The 256 pairs (x_n, x_{n+1}) / 256 of the rule x_{n+1} = (5 x_n + 1) mod 256 from x_0 = 0, the last pair closing
the cycle back to x_0. (b) The 256 pairs (u_{2k}, u_{2k+1}) of the first 512 numbers of MT19937 with the seed 1190.
The asserts check that the rule runs through all 256 values, that its pairs lie on the five lines x_{n+1} = 5 x_n +
1 - 256 k with k from 0 to 4, and that the MT19937 pairs fill each quarter of the square.
"""

from _f2_11 import lcg, uniforms

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = lcg()
PAIRS = list(zip(XS, XS[1:] + XS[:1]))
assert len(XS) == 256 and sorted(XS) == list(range(256)) and XS[:7] == [0, 1, 6, 31, 156, 13, 66]
assert sorted({(5 * x + 1 - y) // 256 for x, y in PAIRS}) == [0, 1, 2, 3, 4]
assert all((5 * x + 1 - y) % 256 == 0 for x, y in PAIRS)
U = uniforms(1190, 512)
MT = list(zip(U[0::2], U[1::2]))
assert len(MT) == 256 and all(sum(1 for a, b in MT if (a < 0.5) == i and (b < 0.5) == j) > 40
                              for i in (False, True) for j in (False, True))

ALT = ("Two square panels, each a scatter of 256 dots with both axes from 0 to 1. (a) The dots lie on five parallel "
       "straight lines that rise steeply from left to right, each crossing the square from the bottom edge to the top "
       "edge. (b) The dots scatter over the whole square with no lines or pattern.")


def square(c, pts, a, b):
    f = ph.Frame(c, (0, 1), (0, 1), box=(0, 0, 1.8, 1.8))
    f.axes(a, b, "", "", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), grid=False, over=0.1)
    for x, y in pts:
        f.point(x, y, color="accent", r=1.1)
    c.segment(f(1, 0), f(1, 1), color="muted", width=style.CONSTR)
    c.segment(f(0, 1), f(1, 1), color="muted", width=style.CONSTR)


@figure("f2-11-exr-lcg", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1), alt=ALT)
def lcg_fig(a, b):
    square(a, [(x / 256, y / 256) for x, y in PAIRS], "x_n/256", "x_{n+1}/256")
    square(b, [(float(x), float(y)) for x, y in MT], "u_{2k}", "u_{2k+1}")
