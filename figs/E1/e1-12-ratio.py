"""E1, Chapter 12, fig:mxw-ratio. The ratio kappa eps0 omega / sigma of the displacement current to the current of
charges against the frequency f, both on log scales: log10 ratio = log10 f + log10(2 pi kappa eps0 / sigma).
Copper: sigma = 5.95e7 S/m, kappa = 1, offset -18.03. Sea water: sigma = 5 S/m, kappa = 80, offset -9.05, drawn
solid up to 1e10 Hz (kappa of water falls above a few GHz) and dashed after. Window glass: sigma = 1e-12 S/m,
kappa = 7, offset +2.59."""

import math

from _e1_12 import EPS0

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph on logarithmic scales of the ratio of the displacement current to the current of charges, against "
       "the frequency from 1 hertz to 10 to the 12 hertz. Three straight parallel lines rise by one decade per "
       "decade. Window glass is above the line of ratio 1 at every frequency. Sea water crosses it near 1 gigahertz "
       "and is dashed above 10 gigahertz. Copper stays far below it, near 10 to the minus 6 even at 10 to the 12 "
       "hertz.")

MATS = (("copper", 5.95e7, 1, "series1", "solid"), ("sea water", 5.0, 80, "series2", "solid"),
        ("glass", 1e-12, 7, "series3", "solid"))


def offset(sigma, kappa):
    return math.log10(2 * math.pi * kappa * EPS0 / sigma)


@figure("e1-12-ratio", size=(WIDE, 2.5), alt=ALT)
def ratio(c):
    f = ph.Frame(c, (0, 12), (-12, 8), box=(0, 0, 5.0, 3.0))
    f.axes(r"f", r"I_d/I", xunit="Hz", xticks=[0, 3, 6, 9, 12], yticks=[-12, -6, 0, 6],
           xticklabels=["1", "10^{3}", "10^{6}", "10^{9}", "10^{12}"],
           yticklabels=["10^{-12}", "10^{-6}", "1", "10^{6}"])
    c.path([f(0, 0), f(12, 0)], color="muted", width=style.VECTOR, dash="dashed")
    for name, sigma, kappa, col, _ in MATS:
        k = offset(sigma, kappa)
        x0 = max(0.0, -12 - k)
        x1 = min(12.0, 8 - k)
        if name == "sea water":
            f.curve(lambda x: x + k, x0, 10, color=col)
            f.curve(lambda x: x + k, 10, x1, color=col, dash="dashed")
            f.point(-k, 0, color=col)
            c.text(f(3.2, 3.2 + k), name, pos="above left", color=col)
        else:
            f.curve(lambda x: x + k, x0, x1, color=col)
            xl = 10.0 if name == "copper" else 1.8
            c.text(f(xl, xl + k), name, pos="above left", color=col)
