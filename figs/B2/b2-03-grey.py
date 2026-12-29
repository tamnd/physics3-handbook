"""B2, Chapter 3, fig:ghg-grey, Section 2 (a grey layer). The temperature of the surface under a grey layer against
its absorptivity epsilon, T_s = T_e [2/(2 - epsilon)]^(1/4) (eq:ghg-grey) with T_e = 255.4 K, from 255.4 K at epsilon
= 0 to 303.7 K at epsilon = 1, and the temperature of the layer, 2^(-1/4) T_s, from 214.8 K to 255.4 K. The dashed
lines mark 288 K, which needs epsilon = 0.763; the layer is then at 242.2 K."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import T_E, T_S  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402


def ts(e: float) -> float:
    return T_E * (2 / (2 - e)) ** 0.25


EPS = 2 - 2 * (T_E / T_S) ** 4
assert round(EPS, 3) == 0.763 and round(ts(1), 1) == 303.7 and round(T_E / 2 ** 0.25, 1) == 214.8
assert round(T_S / 2 ** 0.25, 1) == 242.2

ALT = ("A graph of temperature in kelvin, from 200 to 320, against the absorptivity epsilon from 0 to 1. The upper "
       "curve, labelled surface, rises from 255 at epsilon 0 to 304 at epsilon 1, more steeply towards the right. "
       "The lower curve, labelled layer, rises from 215 to 255. Dashed lines from the temperature axis at 288 K "
       "and from the epsilon axis at 0.763 meet on the upper curve.")


@figure("b2-03-grey", size=(4.4, 2.6), aspect="auto", alt=ALT)
def grey(c):
    ph.plot_frame(c, 0, 1, 200, 320, x=r"\varepsilon", y="T", yunit="K", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
                  xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=[200, 220, 240, 260, 280, 300, 320],
                  grid=False)
    es = [i / 200 for i in range(201)]
    c.curve([(e, ts(e)) for e in es], color="series2", width=1.6)
    c.curve([(e, ts(e) / 2 ** 0.25) for e in es], color="series1", width=1.6)
    c.text((0.1, ts(0.1) + 4), "surface", pos="above", color="series2")
    c.text((0.1, ts(0.1) / 2 ** 0.25 + 4), "layer", pos="above", color="series1")
    c.segment((0, T_S), (EPS, T_S), color="ink", dash="dashed", width=0.5)
    c.segment((EPS, 200), (EPS, T_S), color="ink", dash="dashed", width=0.5)
    c.point((EPS, T_S), r"288\ \mathrm{K}", pos="above left")
    c.label((EPS + 0.005, 208), r"0.763", pos="right")
