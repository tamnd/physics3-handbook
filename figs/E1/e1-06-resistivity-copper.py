"""E1, Chapter 6, fig:cur-resistivity-copper. The resistivity of copper against the temperature.

The recommended values of Matula 1979, Table 2 (data/E1/resistivity-nist/extract/copper.csv), with the stated
uncertainties as error bars. (a) From 0 to the melting point 1357.6 K on linear scales: above about 150 K the curve
is close to a straight line. The line is the least-squares fit to the five rows from 250 K to 350 K, weighted by
the error bars; its slope over its value at 293 K is alpha = 4.0e-3 per K (Example ex:cur-copper-heat). (b) On
log-log scales from 1 K: below about 10 K the resistivity stops falling at the residual value 2.0e-11 ohm m of the
sample, which comes from impurities and defects; between, it falls steeply.
"""

import math

import numpy as np

from _e1_06 import log_axis, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, RHO, U = table("resistivity-nist", "copper")
Y = RHO * 1e8                     # in 1e-8 ohm m
DY = Y * U / 100
SEL = (T >= 250) & (T <= 350)
FIT = ph.linear_fit(T[SEL], Y[SEL], DY[SEL])
ALPHA = FIT.slope / FIT(293.0)
assert SEL.sum() == 5 and abs(ALPHA - 4.03e-3) < 0.02e-3, ALPHA
assert abs(Y[0] - 0.002) < 1e-9 and abs(T[-1] - 1357.6) < 1e-9

ALT = ("Two graphs of the resistivity of copper. The first has the temperature from 0 to 1400 kelvin across and the "
       "resistivity from 0 to 11 times 10 to the minus 8 ohm metres up. The points rise slowly at first, then "
       "along an almost straight line to about 10.2 at the melting point. A straight line fitted near room "
       "temperature follows the points from about 150 to 800 kelvin and passes a little below them at the "
       "highest temperatures. The second graph has log scales: from 1 to 10 kelvin the points are flat at 2 "
       "times 10 to the minus 11 ohm metres; from 20 to 100 kelvin they rise steeply; above 100 kelvin they rise "
       "about in proportion to T.")


@figure("e1-06-resistivity-copper", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def rho(a, b):
    f = ph.Frame(a, (0, 1400), (0, 11), box=(0, 0, 3.0, 2.6))
    f.axes("T", r"\rho", "K", r"10^{-8}\ \text{Ω}\,m", xticks=[0, 400, 800, 1200], yticks=[0, 2, 4, 6, 8, 10])
    f.curve(lambda t: FIT(t), 0, 1400, color="accent", width=style.VECTOR, dash="dashed")
    f.errorbars(T, Y, DY, r=1.3)
    a.label(f(1000, FIT(1000)), r"\text{fit near } 293\ \mathrm{K}", pos="below right", color="accent",
            size="footnotesize")
    a.caption = "linear scales"

    g = ph.Frame(b, (0, math.log10(2000)), (-11.0, -6.8), box=(0, 0, 3.0, 2.6))
    for k in (0, 1, 2, 3):
        b.path([g(k, -11.0), g(k, -6.8)], color="light", width=style.GRID)
    for k in (-11, -10, -9, -8, -7):
        b.path([g(0, k), g(math.log10(2000), k)], color="light", width=style.GRID)
    b.path([g(0, -11.0), g(math.log10(2000), -11.0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    b.path([g(0, -11.0), g(0, -6.8) + (0, 0.25)], color="ink", width=style.AXIS, arrow="->")
    log_axis(b, g, "x", 0, 3, -11.0)
    log_axis(b, g, "y", -11, -7, 0)
    b.label(g(math.log10(2000), -11.0) + (0.25, 0), r"T\ (\mathrm{K})", pos="right", gap=3)
    b.label(g(0, -6.8) + (0, 0.25), r"\rho\ (\Omega\,\mathrm{m})", pos="right", gap=4)
    for t, y in zip(T, RHO):
        b.point(g(math.log10(t), math.log10(y)), r=1.3)
    b.label(g(0.5, math.log10(2e-11)), r"\text{residual}", pos="above", size="footnotesize")
    b.caption = "log scales"
