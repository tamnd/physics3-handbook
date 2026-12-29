"""B2, Chapter 3, fig:ghg-ex-half, the exercises (exr:ghg-half). A grey layer with epsilon = 0.5 over a surface that
absorbs F = 241.2 W/m^2 of sunlight. The four infrared flows are marked A (from the surface), B (through the layer),
C (from the layer to space) and D (from the layer to the surface), with no values: the answers are A = 321.6,
B = 160.8, C = D = 80.4 W/m^2, T_s = 274.4 K and T_a = 230.8 K."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import F, SIGMA, layer_flows  # noqa: E402

from phb.figlib import figure  # noqa: E402

EPS = 0.5
A = 2 * F / (2 - EPS)
assert (round(A, 1), round((1 - EPS) * A, 1), round(EPS * A / 2, 1)) == (321.6, 160.8, 80.4)
assert round((A / SIGMA) ** 0.25, 1) == 274.4 and round((A / 2 / SIGMA) ** 0.25, 1) == 230.8

ALT = ("A diagram of a shaded strip, the surface, at the bottom and a tinted strip, the layer, marked epsilon "
       "equals 0.5, above it, with space at the top. An arrow of sunlight F equals 241.2 goes down to the surface. "
       "An arrow A goes up from the surface to the layer and a thinner arrow B goes on through the layer to space. "
       "Two arrows leave the layer, C up to space and D down to the surface.")


@figure("b2-03-ex-half", size=(3.8, 2.6), aspect="equal", alt=ALT)
def ex_half(c):
    layer_flows(c, r"F = 241.2", "A", "C", "D", through="B", ts=r"T_\mathrm{s}", ta=r"T_\mathrm{a}",
                eps=r"\varepsilon = 0.5")
    c.label((6.1, 3.9), r"\mathrm{W/m^2}", pos="right")
