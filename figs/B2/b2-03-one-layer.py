"""B2, Chapter 3, fig:ghg-one-layer, Section 2 (one black layer). The model with one layer, clear to sunlight and
black to infrared, over a surface. Sunlight F = 241.2 W/m^2 reaches the surface; the surface sends sigma T_s^4 =
2F = 482.5 W/m^2 up and the layer absorbs all of it; the layer, at T_a = T_e = 255.4 K, sends 241.2 W/m^2 up to
space and the same down. The surface is at 2^(1/4) T_e = 303.7 K (eq:ghg-one-layer, ex:ghg-one-layer)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import F, SIGMA, T_E, layer_flows  # noqa: E402

from phb.figlib import figure  # noqa: E402

TS = 2 ** 0.25 * T_E
assert round(TS, 1) == 303.7 and round(SIGMA * TS ** 4, 1) == 482.5 and round(SIGMA * T_E ** 4, 1) == 241.2

ALT = ("A diagram of a shaded strip, the surface, at the bottom and a tinted strip, the layer, above it, with space "
       "at the top. An arrow of sunlight F equals 241.2 goes from space through the layer down to the surface. An "
       "arrow sigma T s to the fourth equals 482.5 goes up from the surface and ends at the layer. Two arrows "
       "leave the layer, sigma T a to the fourth equals 241.2 up to space and the same down to the surface. The "
       "surface is marked T s equals 303.7 K and the layer T a equals 255.4 K.")


@figure("b2-03-one-layer", size=(4.4, 2.9), aspect="equal", alt=ALT)
def one_layer(c):
    layer_flows(c, r"F = 241.2", r"\sigma T_\mathrm{s}^4 = 482.5", r"\sigma T_\mathrm{a}^4 = 241.2",
                r"\sigma T_\mathrm{a}^4 = 241.2", ts=r"T_\mathrm{s} = 303.7\ \mathrm{K}",
                ta=r"T_\mathrm{a} = 255.4\ \mathrm{K}")
    c.label((6.1, 3.9), r"\mathrm{W/m^2}", pos="right")
