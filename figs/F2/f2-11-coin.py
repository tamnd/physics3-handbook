"""F2, Chapter 11, fig:mcp-coin. The density of the coin of Chapter 7 with correlated lengths (sec:mcp-correlated).

(a) The first 2000 simulated pairs (D - CN_D, H - CN_H) of coin_pairs(CN_R), normal with the correlation CN_R. (b)
The first 2000 pairs of coin_shared_values(), the shared zero and the two readings as rectangles. (c) The histograms
of the 10^6 densities of each way and of independent normal pairs (coin_pairs(0)), drawn as densities in cells
0.005 g/cm^3 wide from 7.0 to 7.5 g/cm^3, as outlines, with bars under them for the three 95 percent intervals of
tbl:mcp-coin. The asserts check the numbers of the caption and of the table.
"""

import math

from _f2_11 import CN_D, CN_H, CN_R, coin, coin_pairs, coin_shared, coin_shared_values, hist, ibar, steps

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 2000
D1, H1, M1 = coin_pairs(CN_R)
D2, H2, M2 = coin_shared_values()
D0, H0, M0 = coin_pairs(0.0)
NORM = list(zip(D1[:N] - CN_D, H1[:N] - CN_H))
SHARED = list(zip(D2[:N] - CN_D, H2[:N] - CN_H))
LIM = 0.045
assert f"{CN_R:.3f}" == "0.941" and all(abs(x) < LIM and abs(y) < LIM for x, y in NORM + SHARED)
assert max(abs(v) for p in NORM for v in p) > 0.035 and max(abs(v) for p in SHARED for v in p) < 0.025


def rho(d, h, m):
    return 4 * m / (math.pi * d ** 2 * h) * 1000


WAYS = (  # summary, values, name, colour, dash
    (coin(CN_R), rho(D1, H1, M1), r"r = 0.941", "accent", "solid"),
    (coin_shared(), rho(D2, H2, M2), r"\text{shared zero}", "ink", "solid"),
    (coin(0.0), rho(D0, H0, M0), r"r = 0", "muted", "dashed"),
)
TABLE = (("7.2575", "0.05254", "7.1554", "7.3614"), ("7.2575", "0.05251", "7.1678", "7.3484"),
         ("7.2574", "0.04559", "7.1687", "7.3474"))
DENS = []
for (s, v, *_), t in zip(WAYS, TABLE):
    assert (f"{s['mean']:.4f}", f"{s['sd']:.5f}", f"{s['sym'][0]:.4f}", f"{s['sym'][1]:.4f}") == t
    assert ((v < 7.0) | (v >= 7.5)).sum() < 5
    DENS.append(hist(v, 7.0, 7.5, 100))
TOP = 10.0
assert max(DENS[0]) < max(DENS[2]) < 0.92 * TOP and max(DENS[1]) < max(DENS[0])

ALT = ("Three panels. (a) A scatter of 2000 dots of D - 21.21 mm against H - 1.95 mm, both from -0.045 to 0.045 mm: an"
       " ellipse of dots along the rising diagonal, densest at the centre. (b) The same axes: 2000 dots in a narrow "
       "band along the rising diagonal with straight edges, ending at about plus and minus 0.025 mm. (c) Three "
       "histogram outlines of rho in g/cm^3, from 7.0 to 7.5, drawn as densities from 0 to 10, all centred near 7.257:"
       " a solid red bell peaking at about 7.6; a solid black shape, flatter on top at about 5.7 and with steeper "
       "sides; and a dashed grey bell, narrower, peaking at about 8.8. Under the plot, three bars in the same colours:"
       " r = 0.941 from 7.1554 to 7.3614, shared zero from 7.1678 to 7.3484, and r = 0 from 7.1687 to 7.3474.")


def scatter(c, pts):
    f = ph.Frame(c, (-LIM, LIM), (-LIM, LIM), box=(0, 0, 1.45, 1.45))
    f.axes(r"D - 21.21", r"H - 1.95", "mm", "mm", xticks=(-0.04, 0, 0.04), yticks=(-0.04, 0, 0.04), grid=False,
           over=0.1)
    for x, y in pts:
        f.point(x, y, color="accent", r=0.7)


@figure("f2-11-coin", size=(FULL, 2.6), panels=3, share=False, ratios=(1, 1, 1.25), alt=ALT)
def coin_fig(a, b, c):
    scatter(a, NORM)
    scatter(b, SHARED)
    f = ph.Frame(c, (7.0, 7.5), (0, TOP), box=(0, 0, 1.8, 1.45))
    f.axes(r"\rho", r"p(\rho)", "g/cm^3", "cm^3/g", xticks=(7.0, 7.25, 7.5), yticks=(0, 5, 10), grid=False,
           over=0.1)
    for row, ((s, _, name, col, dash), d) in enumerate(zip(WAYS, DENS)):
        steps(c, f, d, 7.0, 0.005, color=col, k=None, dash=dash)
        ibar(c, f, *s["sym"], row, name, color=col, step=0.21, top=0.42)
