"""Q1, Chapter 3, fig:bbr-solar. The spectrum of the Sun above the air (ASTM E-490, data/Q1/solar-am0) from 0.2
to 2.5 micrometres, and the spectrum at 1 au of a black-body sphere of the radius of the Sun at 5772 K.

The program checks the numbers of the alt text: the highest point of E-490 near 0.45 um (about 2140), the peak of
the black-body curve at 502 nm (about 1780), the E-490 points below the curve at 0.3 um and above it at 0.45 um,
and the integral of E-490 (1366.1 W/m^2).
"""

from _q1_03 import B_WIEN, T_SUN, e490, sun_planck

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SPEC = e490()
TOT = sum((SPEC[i + 1][0] - SPEC[i][0]) * (SPEC[i + 1][1] + SPEC[i][1]) / 2 for i in range(len(SPEC) - 1))
assert abs(TOT - 1366.1) < 0.1
SHOW = [p for p in SPEC if 0.2 <= p[0] <= 2.5]
TOP = max(SHOW, key=lambda p: p[1])
assert 0.445 < TOP[0] < 0.455 and 2100 < TOP[1] < 2200
PEAK = sun_planck(B_WIEN / T_SUN * 1e6)
assert 1770 < PEAK < 1790


def near(lam: float) -> float:
    return min(SPEC, key=lambda p: abs(p[0] - lam))[1]


assert near(0.3) < sun_planck(0.3) and near(0.45) > sun_planck(0.45)

ALT = ("A plot of spectral irradiance in W per square metre per micrometre, from 0 to 2500, against wavelength from "
       "0.2 to 2.5 micrometres. A shaded band marks the visible light from 0.4 to 0.7 micrometres. A jagged line, "
       "the measured spectrum of the Sun above the air, rises steeply from the ultraviolet to about 2140 near 0.45 "
       "micrometres and falls slowly into the infrared. A smooth dashed curve for a black body at 5772 K peaks at "
       "about 1780 near 0.50 micrometres. The measured line is below the curve in the ultraviolet, above it in the "
       "blue, and close to it in the red and the infrared.")


@figure("q1-03-solar", size=(FULL, 2.6), alt=ALT)
def solar(c):
    g = ph.Frame(c, (0.2, 2.5), (0, 2500), box=(0, 0, 9.0, 3.4))
    g.axes(r"\lambda\;(\mu\mathrm{m})", r"E_\lambda\;(\mathrm{W\,m^{-2}}\,\mu\mathrm{m^{-1}})", "", "",
           xticks=[0.5, 1.0, 1.5, 2.0, 2.5], yticks=[0, 500, 1000, 1500, 2000])
    c.region([g(0.4, 0), g(0.7, 0), g(0.7, 2500), g(0.4, 2500)], color="series3", k=0.85)
    c.text(g(0.55, 2490), "visible", pos="below", size="footnotesize")
    g.curve(([p[0] for p in SHOW], [p[1] for p in SHOW]), color="series1", width=style.CTRL)
    c.text(g(0.95, 1350), "the Sun, ASTM E-490", pos="right", size="footnotesize", color="series1")
    g.curve(lambda l: sun_planck(l), 0.2, 2.5, color="series2", width=style.VECTOR, dash="dashed")
    c.text(g(1.25, 700), r"black body, $5772\ \mathrm{K}$", pos="right", size="footnotesize", color="series2")
