"""F5, Chapter 9, fig:bvp-fin. The pin fin theta'' = mu^2 theta by central differences.

(a) As Example_fin of diff_test.go (fin of _f5_09), mu = sqrt(40) per m, L = 50 mm, theta_b = 40 K: the exact
solution 40 cosh(mu (L - x))/cosh(mu L) (accent) and the grid of 5 intervals (dots), which lies above it by at most
6.1e-4 K, at the tip. (b) log10 |error| of the tip against log10 n for n = round(10^(t/10)), t from 7 to 60, with the
ghost point (accent dots, joined) and with the first-order tip row of Example_finOneSided (dashed); the dotted line
is the h^2 law 1.536e-4 (10/n)^2 of the ghost point. The ghost point reaches 1.8e-8 K at n = 1000; up to n = 5000
the points scatter about the law, and from n = 6310 on rounding keeps the error above 1e-8 K, up to 1.5e-3 K at
n = 10^6.
"""

import math

from _f5_09 import fin

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MU, L, THB = math.sqrt(40.0), 0.05, 40.0
EXACT = THB / math.cosh(MU * L)
assert (f"{MU:.4f}", f"{EXACT:.6f}") == ("6.3246", "38.080076")


def theta(x):
    return THB * math.cosh(MU * (L - x)) / math.cosh(MU * L)


TH5 = fin(MU, L, THB, 5)
ERR5 = [TH5[i] - theta(i * L / 5) for i in range(6)]
assert max(abs(e) for e in ERR5) < 1e-3 and f"{ERR5[5]:.3e}" == "6.140e-04"
NS = sorted({round(10 ** (t / 10)) for t in range(7, 61)})
GHOST = {n: fin(MU, L, THB, n)[n] - EXACT for n in NS}
ONE = {n: fin(MU, L, THB, n, ghost=False)[n - 1] - EXACT for n in NS}
assert f"{GHOST[10]:.3e}" == "1.536e-04" and f"{GHOST[1000]:.1e}" == "1.8e-08"
assert (f"{GHOST[10000]:+.1e}", f"{GHOST[100000]:+.1e}", f"{GHOST[1000000]:+.1e}") == ("-1.5e-07", "-1.0e-07",
                                                                                     "+1.5e-03")
assert all(abs(GHOST[n]) > 1e-8 for n in NS if n >= 6310)
assert all(abs(GHOST[n]) > 1e-9 for n in NS)
assert f"{ONE[10]:.3e}" == "1.853e-01"
LAW = 1.536e-4


def lg(v):
    return math.log10(abs(v))


ALT = ("Two plots side by side. Left, theta from 37.5 to 40.5 K against x from 0 to 50 mm. An accent curve falls "
       "gently from 40 at x = 0 to about 38.1 at x = 50 and flattens at the end. Six black dots lie on it at x = 0, "
       "10, 20, 30, 40 and 50. Right, log10 of the absolute error of the tip, from -10 to 0, against n from 10 to "
       "10 to the 6 on a logarithmic scale. Accent dots joined by a line fall from about -3.2 at n = 5 along a "
       "dotted straight line of slope -2, labelled h squared, to about -8.8 near n = 3000, scatter there, rise "
       "to about -6.8 at n = 10 to the 4 and climb to about -2.8 at n = 10 to the 6. A dashed line, labelled "
       "first order, falls from about -0.4 at n = 5 to about -4.7 at n = 10 to the 5 and meets the accent dots "
       "at n = 10 to the 6.")


@figure("f5-09-fin", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def fin_fig(a, b):
    g = ph.Frame(a, (0, 52), (37.5, 40.5), box=(0, 0, 2.3, 1.8))
    g.axes("x", "\\theta", "mm", "K", xticks=[0, 10, 20, 30, 40, 50], yticks=[38, 39, 40], grid=False,
           xat=37.5)
    xs = [i * 0.5 for i in range(101)]
    g.curve((xs, [theta(x / 1000) for x in xs]), color="accent", width=style.CURVE)
    for i in range(6):
        g.point(10 * i, TH5[i], r=1.9)
    a.text(g(25, theta(0.025)), "exact", pos="above right", color="accent")
    a.label(g(30, theta(0.030)), "n = 5", pos="below left")
    a.caption = "the temperature"
    h = ph.Frame(b, (0.5, 6.3), (-10.5, 0.5), box=(0, 0, 2.3, 1.8))
    h.axes("n", "\\log_{10}\\lvert\\text{error}\\rvert", "", "K", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10", "10^{2}", "10^{3}", "10^{4}", "10^{5}", "10^{6}"], yticks=[-10, -8, -6, -4, -2, 0],
           grid=False, xat=-10.5, yat=0.5)
    h.curve(([math.log10(5), 4.3], [lg(LAW * (10 / 5) ** 2), lg(LAW * (10 / 10 ** 4.3) ** 2)]), color="muted",
            width=style.CTRL, dash="dotted")
    h.curve(([math.log10(n) for n in NS], [lg(ONE[n]) for n in NS]), color="ink", width=style.CTRL, dash="dashed")
    pts = [(math.log10(n), lg(GHOST[n])) for n in NS]
    h.curve(([p[0] for p in pts], [p[1] for p in pts]), color="accent", width=style.CTRL)
    for x, y in pts:
        h.point(x, y, r=1.3, color="accent")
    b.label(h(2.5, -7.4), "h^2", pos="below left", color="mutedtext")
    b.text(h(2.2, -1.2), "first order", pos="above right")
    b.text(h(0.75, -8.6), "ghost point", pos="below right", color="accent")
    b.caption = "the error of the tip"
