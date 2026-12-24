"""Q1, Chapter 9, fig:frh-vapour. (a) The vapour pressure of mercury against the temperature from the fit
p = 8.7 x 10^(9 - 3110 K/T) Pa of Rapior, Sengstock and Baev (2006), their Eq. 7 for 300 K to 500 K
(data/Q1/rapior2006, docstring of fetch.py), on a logarithmic axis. The bands mark the temperatures of Franck and
Hertz (110 to 115 degrees Celsius, 1914) and of Rapior and his colleagues (140 to 200 degrees Celsius). (b) The mean
free path for exciting collisions, l = k_B T/(p sigma) (eq:frh-free-path), with sigma = 2.1e-19 m^2 from the same
paper. The program checks the values of the text: 84.6 Pa at 115 degrees Celsius, and 1192 Pa and l = 0.0250 mm at
180 degrees Celsius.
"""

import math

from _q1_01 import K_B, log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels against the temperature from 100 to 220 degrees Celsius. Panel a: the vapour pressure of mercury on "
       "a logarithmic axis from 10 to ten thousand pascal rises as a slightly bent line from about 40 Pa to about "
       "4300 Pa. A narrow band near 112 degrees is labelled 1914, and a wide band from 140 to 200 degrees is labelled "
       "2006. Panel b: the mean free path for exciting collisions on a logarithmic axis from 0.01 to 1 millimetre "
       "falls from about 0.6 mm to about 0.008 mm. A dot at 180 degrees marks 0.025 mm.")

SIGMA = 2.1e-19


def p_hg(tc: float) -> float:
    return 8.7 * 10 ** (9 - 3110 / (tc + 273.15))


def ell_mm(tc: float) -> float:
    return K_B * (tc + 273.15) / (p_hg(tc) * SIGMA) * 1e3


assert f"{p_hg(115):.1f}" == "84.6" and f"{p_hg(180):.0f}" == "1192" and f"{ell_mm(180):.4f}" == "0.0250"


def bands(c, g, y0, y1):
    for lo, hi, name in ((110, 115, "1914"), (140, 200, "2006")):
        c.region([g(lo, y0), g(hi, y0), g(hi, y1), g(lo, y1)], color="muted", k=0.85)
        c.text(g((lo + hi) / 2, y1), name, pos="below", size="footnotesize", gap=3)


@figure("q1-09-vapour", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def vapour(a, b):
    g = ph.Frame(a, (100, 220), (1, 4), box=(0, 0, 4.0, 3.0))
    g.axes("", "", xticks=range(100, 221, 40), yticks=[], grid=False)
    a.text(g(160, 1) + (0, -0.45), "temperature (°C)", pos="below", size="footnotesize")
    log_ticks(a, g, 1, 4, 100, "y")
    bands(a, g, 1, 4)
    a.text(g(100, 4) + (0.15, 0.25), "$p$ (Pa)", pos="right", size="footnotesize")
    g.curve(lambda t: math.log10(p_hg(t)), 100, 220, color="series1", width=style.CURVE)
    a.caption = "vapour pressure"
    h = ph.Frame(b, (100, 220), (-2.3, 0), box=(0, 0, 4.0, 3.0))
    h.axes("", "", xticks=range(100, 221, 40), yticks=[], grid=False)
    b.text(h(160, -2.3) + (0, -0.45), "temperature (°C)", pos="below", size="footnotesize")
    log_ticks(b, h, -2, 0, 100, "y", labels={-2: "0.01", -1: "0.1", 0: "1"})
    bands(b, h, -2.3, 0)
    b.text(h(100, 0) + (0.15, 0.25), "mean free path (mm)", pos="right", size="footnotesize")
    h.curve(lambda t: math.log10(ell_mm(t)), 100, 220, color="series1", width=style.CURVE)
    b.point(h(180, math.log10(ell_mm(180))), color="ink", r=2.0)
    b.label(h(180, math.log10(ell_mm(180))), r"0.025\ \mathrm{mm}", pos="above right", size="footnotesize", gap=3)
    b.caption = "mean free path"
