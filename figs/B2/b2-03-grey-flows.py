"""B2, Chapter 3, fig:ghg-grey-flows, Section 2 (a grey layer). A grey layer of absorptivity epsilon = 0.763 over a
surface at 288 K. Sunlight F = 241.2 W/m^2 reaches the surface; the surface sends sigma T_s^4 = 390.1 W/m^2 up; the
layer absorbs the share epsilon and lets (1 - epsilon) sigma T_s^4 = 92.4 W/m^2 through to space; the layer, at T_a =
288 K / 2^(1/4) = 242.2 K, sends epsilon sigma T_a^4 = 148.8 W/m^2 up and the same down (ex:ghg-grey). To space go
92.4 + 148.8 = 241.2 W/m^2."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import SIGMA, T_E, T_S, layer_flows  # noqa: E402

from phb.figlib import figure  # noqa: E402

EPS = round(2 - 2 * (T_E / T_S) ** 4, 3)
TA = T_S / 2 ** 0.25
UP, THROUGH, LAY = SIGMA * T_S ** 4, (1 - EPS) * SIGMA * T_S ** 4, EPS * SIGMA * TA ** 4
assert EPS == 0.763 and round(TA, 1) == 242.2
assert (round(UP, 1), round(THROUGH, 1), round(LAY, 1)) == (390.1, 92.4, 148.8)
assert round(round(THROUGH, 1) + round(LAY, 1), 1) == 241.2

ALT = ("A diagram of a shaded strip, the surface, at the bottom and a tinted strip, the layer, above it, with space "
       "at the top. An arrow of sunlight F equals 241.2 goes down to the surface. An arrow sigma T s to the "
       "fourth equals 390.1 goes up from the surface to the layer, and a thinner arrow, 1 minus epsilon times "
       "sigma T s to the fourth equals 92.4, goes on through the layer to space. Two arrows leave the layer, "
       "epsilon sigma T a to the fourth equals 148.8 up and the same down. The surface is marked T s equals 288 K, "
       "the layer T a equals 242.2 K and epsilon equals 0.763.")


@figure("b2-03-grey-flows", size=(4.6, 2.9), aspect="equal", alt=ALT)
def grey_flows(c):
    layer_flows(c, r"F = 241.2", r"\sigma T_\mathrm{s}^4 = 390.1", r"\varepsilon\sigma T_\mathrm{a}^4 = 148.8",
                r"\varepsilon\sigma T_\mathrm{a}^4 = 148.8", through=r"(1-\varepsilon)\sigma T_\mathrm{s}^4 = 92.4",
                ts=r"T_\mathrm{s} = 288\ \mathrm{K}", ta=r"T_\mathrm{a} = 242.2\ \mathrm{K}",
                eps=r"\varepsilon = 0.763")
    c.label((6.1, 3.9), r"\mathrm{W/m^2}", pos="right")
