"""Q1, Chapter 1, fig:cri-catastrophe. The Rayleigh-Jeans law per unit wavelength, u = 8 pi k T / lambda^4, for a
cavity at 1500 K, from 0 to 10 micrometres.

The program checks that the area from lambda_0 to infinity is 8 pi k T / (3 lambda_0^3): finite for each lambda_0,
and growing without limit as lambda_0 goes to zero.
"""

import math

from _q1_01 import K_B

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = 1500.0
YMAX = 6.0                                          # 10^5 J m^-4


def u(lam_um: float) -> float:
    """u_lambda in 10^5 J m^-4 for lambda in micrometres."""
    return 8 * math.pi * K_B * T / (lam_um * 1e-6) ** 4 / 1e5


def tail(lam0_um: float, n: int = 200000) -> float:
    """The area from lam0 to 1000 lam0 by the midpoint rule, in J/m^3."""
    a, b = lam0_um * 1e-6, 1000 * lam0_um * 1e-6
    h = (b - a) / n
    return sum(8 * math.pi * K_B * T / (a + (k + 0.5) * h) ** 4 for k in range(n)) * h


for lam0 in (1.0, 0.1):
    exact = 8 * math.pi * K_B * T / (3 * (lam0 * 1e-6) ** 3)
    assert abs(tail(lam0) / exact - 1) < 1e-3
LAM_TOP = (8 * math.pi * K_B * T / (YMAX * 1e5)) ** 0.25 * 1e6
assert 0.9 < LAM_TOP < 1.0

ALT = ("A plot of the energy per unit volume per unit wavelength in a cavity at 1500 K against the wavelength "
       "from 0 to 10 micrometres. The Rayleigh-Jeans curve, 8 pi k T over lambda to the fourth, rises without "
       "limit towards short wavelengths. A shaded area under it from 1 micrometre to 10 micrometres is labelled "
       "finite, and the region towards zero wavelength is labelled infinite area.")


@figure("q1-01-catastrophe", size=(WIDE, 2.4), alt=ALT)
def catastrophe(c):
    g = ph.Frame(c, (0, 10), (0, YMAX), box=(0, 0, 5.4, 3.0))
    g.axes(r"\lambda\;(\mu\mathrm{m})", r"u_\lambda", "", r"10^5\,J\,m^{-4}", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 2, 4, 6])
    xs = [1 + 9 * k / 200 for k in range(201)]
    c.region([g(1, 0)] + [g(x, u(x)) for x in xs] + [g(10, 0)], color="accent", k=0.8)
    g.curve(u, LAM_TOP, 10, color="accent")
    c.label(g(1.4, 5.0), r"u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4", pos="right", color="accent")
    c.text(g(3.0, 0.8), "finite area", pos="right", size="footnotesize")
    c.arrow(g(0.5, 3.0), g(0.5, YMAX), color="ink", width=style.CTRL)
    c.segment(g(0.5, 3.4), g(1.6, 3.4), color="muted", width=style.CTRL)
    c.text(g(1.6, 3.4), "infinite area", pos="right", size="footnotesize")
    c.label(g(5, YMAX - 0.6), r"T = 1500\ \mathrm{K}", pos="right")
