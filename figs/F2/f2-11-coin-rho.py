"""F2, Chapter 11, fig:mcp-coin-rho. The density of the coin of Chapter 7 with correlated lengths (sec:mcp-correlated).

The trials of fig:mcp-coin (f2-11-coin.py), the normal pairs of coin_pairs(CN_R) and the shared zero of
coin_shared_values(), carried to the density, with independent normal pairs (coin_pairs(0)) beside them. The
histograms of the 10^6 densities of each way, drawn as densities in cells 0.005 g/cm^3 wide from 7.0 to 7.5 g/cm^3,
as outlines, with bars under them for the three 95 percent intervals of tbl:mcp-coin. The asserts check the numbers
of the caption and of the table.
"""

import math

from _f2_11 import CN_R, coin, coin_pairs, coin_shared, coin_shared_values, hist, ibar, steps

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

D1, H1, M1 = coin_pairs(CN_R)
D2, H2, M2 = coin_shared_values()
D0, H0, M0 = coin_pairs(0.0)
assert f"{CN_R:.3f}" == "0.941"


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

ALT = ("Three histogram outlines of rho in g/cm^3, from 7.0 to 7.5, drawn as densities from 0 to 10, all centred "
       "near 7.257: a solid red bell peaking at about 7.6; a solid black shape, flatter on top at about 5.7 and with "
       "steeper sides; and a dashed grey bell, narrower, peaking at about 8.8. Under the plot, three bars in the same "
       "colours: r = 0.941 from 7.1554 to 7.3614, shared zero from 7.1678 to 7.3484, and r = 0 from 7.1687 to 7.3474.")


@figure("f2-11-coin-rho", size=(FULL, 2.3), alt=ALT)
def coin_rho(c):
    f = ph.Frame(c, (7.0, 7.5), (0, TOP), box=(0, 0, 3.6, 1.6))
    f.axes(r"\rho", r"p(\rho)", "g/cm^3", "cm^3/g", xticks=(7.0, 7.1, 7.2, 7.3, 7.4, 7.5), yticks=(0, 5, 10),
           grid=False, over=0.1)
    for row, ((s, _, name, col, dash), d) in enumerate(zip(WAYS, DENS)):
        steps(c, f, d, 7.0, 0.005, color=col, k=None, dash=dash)
        ibar(c, f, *s["sym"], row, name, color=col, step=0.21, top=0.42)
