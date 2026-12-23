"""T1, Chapter 11, fig:mxr-water-alpha. The density and the volume expansivity of liquid water at 0.101325 MPa.

The isobar of the NIST WebBook from _t1_11.water(), one row each kelvin from 275.15 K to 371.15 K. (a) The density.
(b) The volume expansivity alpha = -(1/rho) d rho/dT by a central difference, in units of 1e-4 per kelvin. A dashed
line marks 277.13 K, where alpha crosses zero by a straight line between the rows and the density is largest.
Asserted: the largest density in the table, 999.975 kg/m3, the zero of alpha, 277.13 K, and alpha at 298.15 K.
"""

from _t1_11 import at, water

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = water()
TS = [r["T_K"] for r in W]
TOP = max(W, key=lambda r: r["rho_kgm3"])
assert round(TOP["rho_kgm3"], 3) == 999.975
LO = max((r for r in W if r["alpha"] < 0), key=lambda r: r["T_K"])
HI = next(r for r in W if r["alpha"] > 0)
T0 = LO["T_K"] + (HI["T_K"] - LO["T_K"]) * (-LO["alpha"]) / (HI["alpha"] - LO["alpha"])
assert round(T0, 2) == 277.13
assert round(at(W, 298.15)["alpha"], 7) == 2.573e-4

ALT = ("Two graphs of liquid water at one atmosphere against the temperature, from 275 to 372 kelvin. (a) The "
       "density in kilograms per cubic metre. It rises a little to its largest value, 999.975, near 277 kelvin, "
       "and then falls ever faster, to about 960 at 371 kelvin. (b) The volume expansivity in units of ten to "
       "the minus four per kelvin. It starts a little below zero, crosses zero at 277.13 kelvin, marked by a "
       "dashed line in both graphs, and rises to about 7.4 at 371 kelvin.")


@figure("t1-11-water-alpha", size=(FULL, 2.3), panels=2, alt=ALT)
def water_alpha(a, b):
    f = ph.Frame(a, (270, 375), (955, 1005), box=(0, 0, 2.0, 1.6))
    f.axes("T", r"\rho", r"\mathrm{K}", r"\mathrm{kg/m^3}", xticks=[275, 300, 325, 350, 375],
           yticks=[960, 970, 980, 990, 1000], grid=True, over=0.12)
    a.path([f(T0, 955), f(T0, 1005)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve((TS, [r["rho_kgm3"] for r in W]), color="series1")
    f.point(TOP["T_K"], TOP["rho_kgm3"], r=1.7)
    a.caption = "density"
    g = ph.Frame(b, (270, 375), (-1, 8), box=(0, 0, 2.0, 1.6))
    g.axes("T", r"\alpha_V", r"\mathrm{K}", r"10^{-4}\,\mathrm{K^{-1}}", xticks=[275, 300, 325, 350, 375],
           yticks=[0, 2, 4, 6, 8], grid=True, over=0.12)
    b.path([g(T0, -1), g(T0, 8)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([g(270, 0), g(375, 0)], color="ink", width=style.CONSTR)
    g.curve((TS, [1e4 * r["alpha"] for r in W]), color="series5")
    b.label(g(T0, 6.5), r"277.13\,\mathrm{K}", pos="right", gap=3)
    b.caption = "expansivity"
