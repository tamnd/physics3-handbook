"""F2, Chapter 11, fig:mcp-coin. The two ways of drawing the correlated lengths of the coin (sec:mcp-correlated).

(a) The first 2000 simulated pairs (D - CN_D, H - CN_H) of coin_pairs(CN_R), normal with the correlation CN_R. (b)
The first 2000 pairs of coin_shared_values(), the shared zero and the two readings as rectangles. The densities of
these trials are in fig:mcp-coin-rho (f2-11-coin-rho.py). The asserts check the numbers of the caption.
"""

from _f2_11 import CN_D, CN_H, CN_R, coin_pairs, coin_shared_values

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

N = 2000
D1, H1, M1 = coin_pairs(CN_R)
D2, H2, M2 = coin_shared_values()
NORM = list(zip(D1[:N] - CN_D, H1[:N] - CN_H))
SHARED = list(zip(D2[:N] - CN_D, H2[:N] - CN_H))
LIM = 0.045
assert f"{CN_R:.3f}" == "0.941" and all(abs(x) < LIM and abs(y) < LIM for x, y in NORM + SHARED)
assert max(abs(v) for p in NORM for v in p) > 0.035 and max(abs(v) for p in SHARED for v in p) < 0.025

ALT = ("Two square panels on the same axes, D - 21.21 mm across and H - 1.95 mm up, both from -0.045 to 0.045 mm. "
       "(a) 2000 dots in an ellipse along the rising diagonal, densest at the centre. (b) 2000 dots in a narrow band "
       "along the rising diagonal with straight edges, ending at about plus and minus 0.025 mm.")


def scatter(c, pts):
    f = ph.Frame(c, (-LIM, LIM), (-LIM, LIM), box=(0, 0, 2.3, 2.3))
    f.axes(r"D - 21.21", r"H - 1.95", "mm", "mm", xticks=(-0.04, 0, 0.04), yticks=(-0.04, 0, 0.04), grid=False,
           over=0.1)
    for x, y in pts:
        f.point(x, y, color="accent", r=0.6)


@figure("f2-11-coin", size=(FULL, 3.1), panels=2, share=False, alt=ALT)
def coin_fig(a, b):
    scatter(a, NORM)
    scatter(b, SHARED)
