"""Q1, Chapter 13, fig:sch-born. The density of ex:sch-parabola, Psi = sqrt(30/L^5) x (L - x) between walls at 0 and
L, drawn as L |Psi|^2 = 30 u^2 (1 - u)^2 against u = x/L. The area from 0 to 1/4 is shaded; it is 53/512 = 0.104.
The mean <x> = L/2 is dashed. The program checks the normalization, the peak 1.875 and the area.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of L times the absolute square of Psi against x over L, from 0 to 1. A smooth hump starts at zero at "
       "0, peaks at 1.875 at one half and falls back to zero at 1. The area under the hump from 0 to 0.25 is shaded "
       "and labelled 0.104. A dashed vertical line at one half is labelled mean of x.")


def dens(u):
    return 30 * u * u * (1 - u) ** 2


N = 20000
TOTAL = sum(dens((i + 0.5) / N) for i in range(N)) / N
LEFT = sum(dens((i + 0.5) / (4 * N)) for i in range(N)) / (4 * N)
assert abs(TOTAL - 1) < 1e-6 and abs(dens(0.5) - 1.875) < 1e-12
assert abs(LEFT - 53 / 512) < 1e-6 and f"{LEFT:.3f}" == "0.104"


@figure("q1-13-born", size=(WIDE, 2.3), alt=ALT)
def born(c):
    g = ph.Frame(c, (0, 1), (0, 2.1), box=(0, 0, 3.4, 1.9))
    g.axes("x/L", r"L|\Psi|^2", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.5, 1, 1.5, 2), grid=False)
    us = [0.25 * i / 100 for i in range(101)]
    c.region([g(0, 0)] + [g(u, dens(u)) for u in us] + [g(0.25, 0)], color="accent", k=0.7)
    g.curve(dens, 0, 1, color="accent", width=style.CURVE, n=400)
    c.path([g(0.5, 0), g(0.5, 2.0)], color="muted", width=style.CTRL, dash="dashed")
    c.label(g(0.5, 2.0), r"\langle x\rangle", pos="right", size="footnotesize")
    c.text(g(0.14, 1.05), "0.104", pos="center", size="footnotesize")
    c.arrow(g(0.14, 0.92), g(0.19, 0.25), color="ink", width=style.CTRL)
