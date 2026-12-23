"""F2, Chapter 11, fig:mcp-draws. Uniform random numbers turned into draws (sec:mcp-method).

Three histograms of 10^5 simulated draws each, drawn as densities, with the exact density as a curve: (a) the
rectangle on [-1, 1] from one uniform number, (b) the triangle on [-1, 1] from the sum of two, (c) the standard normal
by the Box-Muller rule, from -4 to 4. The draws are those of draws(). The asserts check the heights of the caption.
"""

import math

from _f2_11 import DR_N, draws, gauss_pdf, hist, steps

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RECT, TRI, NRM = draws()
DR = hist(RECT, -1, 1, 40)
DT = hist(TRI, -1, 1, 40)
DN = hist(NRM, -4, 4, 40)
assert DR_N == 10 ** 5 and len(RECT) == len(TRI) == len(NRM) == DR_N
assert all(abs(v - 0.5) < 0.04 for v in DR) and max(DT) < 1.05 and abs(max(DT) - 1) < 0.04
assert abs(max(DN) - 0.40) < 0.01 and f"{gauss_pdf(0, 0, 1):.2f}" == "0.40" and (abs(NRM) > 4).sum() < 20
TOP = 1.2

ALT = ("Three panels, each a histogram drawn as a density with a smooth curve over it. (a) x from -1 to 1, density "
       "from 0 to 1.2: the bars are flat at 0.5 and a horizontal line at 0.5 runs along them. (b) The same scales: the"
       " bars form a triangle from 0 at -1 to a peak of 1 at 0 and back to 0 at 1, along two straight lines. (c) z "
       "from -4 to 4, density from 0 to 0.5: the bars form a bell with its peak of 0.40 at 0, and a bell curve follows"
       " them.")


def frame(c, lo, hi, top, xt, yt, name):
    f = ph.Frame(c, (lo, hi), (0, top), box=(0, 0, 1.4, 1.5))
    f.axes(name, f"p({name})", "", "", xticks=xt, yticks=yt, grid=False, over=0.1)
    return f


@figure("f2-11-draws", size=(FULL, 2.2), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def draws_fig(a, b, c):
    f = frame(a, -1.2, 1.2, TOP, (-1, 0, 1), (0, 0.5, 1), "x")
    steps(a, f, DR, -1, 0.05)
    f.curve(([-1, 1], [0.5, 0.5]), color="ink", width=style.CURVE)
    g = frame(b, -1.2, 1.2, TOP, (-1, 0, 1), (0, 0.5, 1), "x")
    steps(b, g, DT, -1, 0.05)
    g.curve(([-1, 0, 1], [0, 1, 0]), color="ink", width=style.CURVE)
    h = frame(c, -4, 4, 0.5, (-4, -2, 0, 2, 4), (0, 0.2, 0.4), "z")
    steps(c, h, DN, -4, 0.2)
    h.curve(lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi), -4, 4, color="ink", width=style.CURVE)
