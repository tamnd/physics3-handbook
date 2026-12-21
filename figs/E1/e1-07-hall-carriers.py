"""E1, Chapter 7, fig:mag-hall-carriers. What the Hall voltage says about the carriers.

(a) Measured Hall voltages of six metals, from the table of Hall coefficients in moderate to high fields of Ashcroft
and Mermin (Table 1.4). For each metal the measured voltage gives nq by eq:mag-hall-voltage. The bar is that nq
divided by -e n_val, where n_val is the number of valence electrons per cubic metre (the valence times the atoms per
cubic metre). The free-electron model gives 1. Lithium (0.8) and sodium (1.2) are near 1. Beryllium (-0.2),
magnesium (-0.4), indium (-0.3) and aluminium (-0.3) are negative: their Hall voltage has the sign of positive
carriers.

(b) The Hall voltage V_H = IB/(n e t) against the number n of carriers per cubic metre, for the current, field and
layer of ex:mag-hall-sensor (I = 1.0 mA, B = 0.10 T, t = 10 um), on logarithmic scales. The sensor of the example
(n = 1.0e22 per cubic metre) gives 6.2 mV; a copper layer of the same size (n = 8.5e28) gives 0.73 nV, about ten
million times less. The shaded bands are the usual ranges of n in doped semiconductors and in metals.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

E = 1.602176634e-19                     # C, exact
I_S, B_S, T_S = 1.0e-3, 0.10, 10e-6     # A, T, m: the sensor of ex:mag-hall-sensor
N_SENSOR, N_CU = 1.0e22, 8.5e28         # per cubic metre

METALS = [("Li", 0.8), ("Na", 1.2), ("Be", -0.2), ("Mg", -0.4), ("In", -0.3), ("Al", -0.3)]


def vhall(n):
    """The Hall voltage in V for the sensor of the example with n carriers per cubic metre."""
    return I_S * B_S / (n * E * T_S)


assert round(vhall(N_SENSOR) * 1e3, 1) == 6.2           # 6.2 mV, as in ex:mag-hall-sensor
assert round(vhall(N_CU) * 1e9, 2) == 0.73              # 0.73 nV
assert 8e6 < vhall(N_SENSOR) / vhall(N_CU) < 9e6        # about ten million times

ALT = ("Two panels. The first is a bar chart for six metals: lithium, sodium, beryllium, magnesium, indium and "
       "aluminium. Each bar is the measured Hall voltage divided by the value that free valence electrons give, so "
       "the free-electron model is a horizontal line at 1. Lithium is at 0.8 and sodium at 1.2. The bars of the "
       "other four metals point down, between minus 0.2 and minus 0.4: their Hall voltage has the sign of positive "
       "carriers. The second panel is a plot on logarithmic scales of the Hall voltage against the number of "
       "carriers per cubic metre, for a current of 1 milliampere, a field of 0.1 tesla and a layer 10 micrometres "
       "thick. It is a straight line that falls as the number grows. A point on the line marks the sensor, with "
       "about 6 millivolts at 10 to the 22 carriers, and another point marks copper, with less than one nanovolt "
       "at about 10 to the 29. Shaded bands mark the ranges of semiconductors and of metals.")


@figure("e1-07-hall-carriers", size=(FULL * 0.95, 2.7), panels=2, share=False, alt=ALT)
def hall_carriers(a, b):
    f = ph.Frame(a, (0, 6.4), (-0.6, 1.5), box=(0, 0, 2.8, 2.5))
    f.axes("", r"\frac{(nq)_\mathrm{Hall}}{-e\,n_\mathrm{val}}", xticks=[], yticks=[-0.5, 0, 0.5, 1.0], grid=True,
           xat=0)
    for i, (name, v) in enumerate(METALS):
        x = 0.7 + i
        col = "accent" if v < 0 else "muted"
        a.region([f(x - 0.3, 0), f(x + 0.3, 0), f(x + 0.3, v), f(x - 0.3, v)], color=col, k=0.55, edge=col)
        a.label(f(x, 0), rf"\mathrm{{{name}}}", pos="above" if v < 0 else "below", size="footnotesize", gap=2.0)
    a.path([f(0, 1.0), f(6.3, 1.0)], color="ink", width=style.CTRL, dash="dashed")
    a.text(f(4.6, 1.0), "free electrons", pos="above", size="footnotesize")
    a.text(f(4.2, -0.5), "sign of positive carriers", pos="below", size="footnotesize", color="accent")
    a.caption = "six metals"

    lx, ly = (20, 30), (-10, -1)
    g = ph.Frame(b, lx, ly, box=(0, 0, 2.8, 2.5))
    b.region([g(20.0, -10), g(25.0, -10), g(25.0, -1), g(20.0, -1)], color="muted", k=0.88)
    b.region([g(28.0, -10), g(29.5, -10), g(29.5, -1), g(28.0, -1)], color="muted", k=0.88)
    g.axes("n", r"V_\mathrm{H}", xunit="m^{-3}", yunit="V", xticks=[20, 22, 24, 26, 28, 30],
           yticks=[-9, -6, -3], xticklabels=[rf"10^{{{k}}}" for k in (20, 22, 24, 26, 28, 30)],
           yticklabels=[rf"10^{{{k}}}" for k in (-9, -6, -3)], grid=True)
    ns = np.linspace(math.log10(I_S * B_S / (0.1 * E * T_S)), 30.0, 50)   # from V_H = 0.1 V, the top
    b.path(g.pts(ns, np.log10(vhall(10 ** ns))), color="accent", width=style.CURVE)
    ps, pc = g(math.log10(N_SENSOR), math.log10(vhall(N_SENSOR))), g(math.log10(N_CU), math.log10(vhall(N_CU)))
    b.point(ps, color="accent")
    b.point(pc, color="accent")
    b.text(g(20.15, -9.3), "semiconductors", pos="right", size="footnotesize")
    b.text(g(28.75, -1.35), "metals", pos="center", size="footnotesize")
    b.segment(ps, g(21.4, -3.8), color="muted", width=style.CTRL)
    b.text(g(20.4, -4.5), "sensor", pos="right", size="footnotesize")
    b.label(g(20.4, -5.45), r"6.2\;\mathrm{mV}", pos="right", size="footnotesize", gap=0)
    b.segment(pc, g(28.3, -7.0), color="muted", width=style.CTRL)
    b.text(g(28.2, -5.55), "copper", pos="right", size="footnotesize")
    b.label(g(28.2, -6.5), r"0.73\;\mathrm{nV}", pos="right", size="footnotesize", gap=0)
    b.caption = "the size of the voltage"
