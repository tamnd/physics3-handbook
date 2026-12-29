"""E4, Chapter 3, fig:fim-clausius-mossotti. eps_r - 1 against x = n alpha/(3 eps0), on log scales.

The dashed line is eps_r - 1 = 3x, the rule with no local field; the solid curve (accent) is the Clausius-Mossotti
relation eps_r - 1 = 3x/(1 - x), drawn up to eps_r - 1 = 100 at x = 0.971, with a dotted line at x = 1. The points:
helium and argon gas at 20 C and one atmosphere, n = p/(k T) = 2.504e25 m^-3, with x from the polarizability of
theory, alpha/(4 pi eps0) = 0.2051e-30 and 1.642e-30 m^3, so x = 2.151e-5 and 1.722e-4, against the measured
eps_r - 1 = 65.0e-6 and 517.2e-6 (ex:fim-noble); liquid carbon tetrachloride, x = 28.14/96.50 = 0.2916 from the
molar polarization of the vapour, against the measured eps_r = 2.238 (eps_r - 1 = 1.238), where the relation gives
2.235 and the rule with no local field 1.875. Liquid water at 25 C has x = 73.8/18.07 = 4.08 (ex:fim-water, which
rounds it to 4.09; the caption has 4.1), beyond x = 1, where (eps_r - 1)/(eps_r + 2) = x has no answer: the region
x > 1 is shaded and the measured eps_r - 1 = 77.3 of water is drawn there as a hollow point. Asserted: these numbers,
and that helium and argon lie within 1 % of the curve and CCl4 within 0.3 %.
"""

import math

from _e4_03b import EPS0
from phb.figlib import FULL, figure, physics as ph, style, tint

KB, NA = 1.380649e-23, 6.02214076e23
N_GAS = 101325 / (KB * 293.15)
assert abs(N_GAS - 2.504e25) < 0.001e25


def x_gas(a):
    """x = n alpha/(3 eps0) for a gas with alpha/(4 pi eps0) = a (m^3)."""
    return N_GAS * 4 * math.pi * a / 3


def cm(x):
    """eps_r - 1 from the Clausius-Mossotti relation."""
    return 3 * x / (1 - x)


HE, AR = x_gas(0.2051e-30), x_gas(1.642e-30)
assert abs(HE - 2.151e-5) < 0.001e-5 and abs(AR - 1.722e-4) < 0.001e-4
assert abs(cm(HE) / 65.0e-6 - 1) < 0.01 and abs(cm(AR) / 517.2e-6 - 1) < 0.01
CCL4 = 28.14 / 96.50
assert round(CCL4, 4) == 0.2916
assert round(1 + cm(CCL4), 3) == 2.235 and round(1 + 3 * CCL4, 3) == 1.875
assert abs(cm(CCL4) / 1.238 - 1) < 0.003
# ex:fim-water: the turning part N_A p^2/(9 eps0 k T) plus the intercept 3.9 cm^3/mol, over 18.07 cm^3/mol
TURN = NA * 6.17e-30 ** 2 / (9 * EPS0 * KB * 298.15) * 1e6
WATER = (TURN + 3.9) / 18.07
assert round(TURN, 1) == 69.9 and round(WATER, 1) == 4.1 and WATER > 1
XTOP = 100 / 103
assert abs(cm(XTOP) - 100) < 1e-9

ALT = ("A plot on log scales of epsilon r minus 1, from 10 to the minus 5 to 100, against x, from 10 to the minus 5 "
       "to 10. A dashed straight line, 3x, rises across the plot. The solid accent curve, 3x over 1 minus x, lies on "
       "the dashed line for small x, bends up away from it above x of about 0.1, and shoots up along a dotted "
       "vertical line at x = 1. The region beyond x = 1 is shaded and marked no answer. Dots on the curve near its "
       "bottom left mark helium and argon gas, and a dot on the curve at x = 0.29 marks liquid CCl4, above the dashed "
       "line. A hollow point for liquid water sits in the shaded region at x = 4.1.")

U0, U1, V0, V1 = -5.0, 1.0, -5.0, 2.0


@figure("e4-03-clausius-mossotti", size=(FULL, 2.9), alt=ALT)
def clausius_mossotti(c):
    f = ph.Frame(c, (U0, U1), (V0, V1), box=(0, 0, 4.2, 2.8))
    c.polygon([f(0, V0), f(U1, V0), f(U1, V1), f(0, V1)], fill=tint("muted", 0.9), color=None, layer=0)
    f.axes("x", "\\varepsilon_\\mathrm{r} - 1", xticks=range(-5, 2), yticks=range(-5, 3),
           xticklabels=[f"10^{{{k}}}" if k not in (0, 1) else str(10 ** k) for k in range(-5, 2)],
           yticklabels=[f"10^{{{k}}}" if k not in (0, 1, 2) else str(10 ** k) for k in range(-5, 3)], over=0.2)
    c.segment(f(0, V0), f(0, V1), color="muted", width=style.CONSTR, dash="dotted")
    us = [U0 + (math.log10(XTOP) - U0) * (1 - (1 - k / 600) ** 3) for k in range(601)]
    f.curve((us, [math.log10(cm(10 ** u)) for u in us]), color="accent")
    f.curve(lambda u: math.log10(3) + u, color="ink", dash="dashed", width=style.VECTOR)
    for x, e1, name, pos in ((HE, 65.0e-6, "helium", "below right"), (AR, 517.2e-6, "argon", "below right")):
        f.point(math.log10(x), math.log10(e1), color="ink", r=1.9)
        c.text(f(math.log10(x), math.log10(e1)), name, pos=pos, gap=3)
    f.point(math.log10(CCL4), math.log10(1.238), color="ink", r=1.9)
    c.label(f(math.log10(CCL4), math.log10(1.238)), "\\mathrm{CCl_4}", pos="left", gap=4)
    uw, vw = math.log10(WATER), math.log10(77.3)
    f.point(uw, vw, color="ink", r=1.9, hollow=True)
    c.text(f(uw, vw), "water", pos="below", gap=3)
    c.text(f(0.5, -3.5), "no answer", pos="center")
    c.label(f(0.62, math.log10(3) + 0.62), "3x", pos="below right", gap=2)
    c.label(f(math.log10(0.8), math.log10(cm(0.8))), "\\dfrac{3x}{1 - x}", pos="left", color="accent", gap=4)
