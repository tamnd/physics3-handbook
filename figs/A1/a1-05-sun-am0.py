"""A1, Chapter 5, fig:spc-sun-am0. The spectrum of sunlight above the air at 1 au, per micrometre of wavelength, from
0.2 to 2.5 um: the standard table ASTM E-490 (astm2000, data/Q1/solar-am0), against the spectrum of a black body at
5772 K with the radius of the Sun at the same distance, pi B_lambda (R_sun / au)^2 (eq:spc-planck). The visible band,
400 to 700 nm, is a strip of colour along the wavelength axis. The dots mark the highest point of the measured curve
and the peak of the black body.

The program checks the numbers of the text: the highest point 2144 W m^-2 um^-1 at 0.4505 um, the black-body peak
at 0.502 um, the temperature 6432 K that Wien's law gives from 0.4505 um, and the sum of the table near 1366 W m^-2.
"""

import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

R_SUN = 6.957e8                             # m, the nominal radius of the Sun (IAU 2015)
AU = 1.495978707e11                         # m
ROWS = s.rows(os.path.join(s.ROOT, "data", "Q1", "solar-am0", "extract", "e490.csv"))
SPEC = [(1000 * r["wavelength_um"], r["irradiance_W_m2_um"]) for r in ROWS]   # nm, W m^-2 um^-1


def body(nm: float) -> float:
    """The irradiance at 1 au of a black body at 5772 K of the radius of the Sun, W m^-2 um^-1."""
    return s.exitance(nm * 1e-9, s.T_SUN) * (R_SUN / AU) ** 2 * 1e-6


TOP = max(SPEC, key=lambda p: p[1])
assert TOP == (450.5, 2144.0)
assert round(s.peak_nm(s.T_SUN)) == 502 and round(s.B_WIEN / 450.5e-9) == 6432
TOTAL = sum((b[0] - a[0]) * 1e-3 * (a[1] + b[1]) / 2 for a, b in zip(SPEC, SPEC[1:]))
assert abs(TOTAL - 1366) < 1

XR, YR = (200.0, 2500.0), (0.0, 2300.0)

ALT = ("A graph of the power of sunlight above the air per square metre and per micrometre, from 0 to 2300 watts per "
       "square metre per micrometre, against the wavelength from 0.2 to 2.5 micrometres. A strip of colour along the "
       "axis marks visible light. The measured curve rises steeply in the ultraviolet to a jagged top, highest at "
       "0.45 micrometres with 2144, and then falls off slowly into the infrared. A smooth dashed curve for a black "
       "body at 5772 kelvin follows it, with its peak at 0.50 micrometres. The dashed curve lies above the measured "
       "one in the ultraviolet and the violet and a little below it in the blue and the green.")


@figure("a1-05-sun-am0", size=(FULL, 2.6), aspect="auto", alt=ALT)
def sun_am0(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 3.4))
    f.axes(r"\lambda\ (\mu\mathrm{m})", r"F_\lambda\ (\mathrm{W\,m^{-2}}\,\mu\mathrm{m}^{-1})", "", "",
           xticks=[500, 1000, 1500, 2000, 2500],
           xticklabels=["0.5", "1", "1.5", "2", "2.5"], yticks=[0, 500, 1000, 1500, 2000])
    s.colour_strip(c, f, 0.0, 70.0, lo=400, hi=700, step=2.0)
    c.path([f(x, y) for x, y in SPEC if XR[0] <= x <= XR[1]], color="series1", width=0.6)
    f.curve(body, XR[0], XR[1], color="ink", width=style.CURVE, dash="dashed", n=500)
    c.point(f(*TOP), color="series1", r=1.8)
    c.label(f(*TOP), r"0.4505\ \mu\mathrm{m}", pos="above right", gap=2, size="footnotesize")
    pk = s.peak_nm(s.T_SUN)
    c.point(f(pk, body(pk)), color="ink", r=1.8)
    c.path([f(pk, body(pk)), f(700, 1350)], color="ink", width=style.CONSTR)
    c.label(f(700, 1350), r"0.502\ \mu\mathrm{m}", pos="right", gap=2, size="footnotesize", halo=True)
    y = 2050
    c.path([f(1700, y), f(1850, y)], color="series1", width=1.2)
    c.text(f(1880, y), "measured, ASTM E-490", pos="right", gap=0, size="footnotesize")
    c.path([f(1700, y - 220), f(1850, y - 220)], color="ink", width=style.CURVE, dash="dashed")
    c.text(f(1880, y - 220), "black body, 5772 K", pos="right", gap=0, size="footnotesize")
