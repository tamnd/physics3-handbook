"""A1, Chapter 7, fig:str-spectrum. The spectrum of the Sun above the air, ASTM E-490 (data/Q1/solar-am0, astm2000),
from 0.2 to 2.5 micrometres, with the area under it shaded, and the spectrum at 1 au of a black-body sphere of the
radius of the Sun at 5772 K, pi B_lambda (R_sun / au)^2. Dashed lines at 0.4 and 0.7 um mark the visible light, and
the numbers give the share of the whole E-490 spectrum (0.12 to 1000 um) in the ultraviolet, the visible and the
infrared.

The program checks the numbers of the caption and the text: the integral of E-490, 1366.1 W/m^2; the shares 8, 39
and 53 percent; the black-body curve integrates to sigma T^4 (R/au)^2 = 1361 W/m^2; and E-490 is below the curve at
0.3 um and above it at 0.45 um.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_07 import AU, R_SUN, SIGMA, T_SUN, band, e490, sun_at_earth, trapz

SPEC = e490()
TOT = trapz(SPEC)
assert abs(TOT - 1366.1) < 0.1
SHARE = [band(SPEC, 0.0, 0.4) / TOT, band(SPEC, 0.4, 0.7) / TOT, band(SPEC, 0.7, 1e4) / TOT]
PCT = [round(100 * s) for s in SHARE]
assert PCT == [8, 39, 53], PCT
assert round(SIGMA * T_SUN ** 4 * (R_SUN / AU) ** 2) == 1361


def near(lam: float) -> float:
    return min(SPEC, key=lambda p: abs(p[0] - lam))[1]


assert near(0.3) < sun_at_earth(0.3) and near(0.45) > sun_at_earth(0.45)
SHOW = [p for p in SPEC if 0.2 <= p[0] <= 2.5]
XR, YR = (0.1, 2.5), (0.0, 2800.0)     # the axis starts at 0.1 to leave room for the name of the UV

ALT = ("A plot of the spectral irradiance of sunlight above the air, from 0 to 2500 watts per square metre per "
       "micrometre, against the wavelength from 0.2 to 2.5 micrometres. The measured spectrum is a jagged line with "
       "the area under it shaded; it rises steeply in the ultraviolet to about 2100 near 0.45 micrometres and falls "
       "slowly into the infrared. A smooth dashed curve for a black body at 5772 K follows it closely, below it in "
       "the blue and above it in the ultraviolet. Dashed lines at 0.4 and 0.7 micrometres mark the visible light. "
       "The shares of the whole spectrum are written in each part: ultraviolet 8 percent, visible 39 percent, "
       "infrared 53 percent.")


@figure("a1-07-spectrum", size=(FULL, 2.6), aspect="auto", alt=ALT)
def spectrum(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 3.4))
    f.axes(r"\lambda\;(\mu\mathrm{m})", r"F_\lambda\;(\mathrm{W\,m^{-2}}\,\mu\mathrm{m^{-1}})", "", "", xticks=[0.5, 1.0, 1.5, 2.0, 2.5],
           yticks=[0, 500, 1000, 1500, 2000, 2500], grid=False)
    pts = f.pts([p[0] for p in SHOW], [p[1] for p in SHOW])
    c.path(list(pts) + [f(SHOW[-1][0], 0), f(SHOW[0][0], 0)], color=None, closed=True, fill="accent!18",
           layer=1)
    c.path(pts, color="ink", width=style.VECTOR)
    f.curve(lambda x: sun_at_earth(x), 0.15, 2.5, color="accent", dash="dashed", width=style.CURVE)
    for x in (0.4, 0.7):
        c.path([f(x, 0), f(x, 2750)], color="muted", width=style.CTRL, dash="dashed")
    for x, words, pct in ((0.25, "UV", PCT[0]), (0.55, "visible", PCT[1]), (1.2, "infrared", PCT[2])):
        c.text(f(x, 2650), words, pos="center")
        c.label(f(x, 2450), f"{pct}\\,\\%", pos="center", math=False)
    c.text(f(1.05, 1150), "measured above the air (E-490)", pos="right")
    c.path([f(0.8, 1150), f(1.05, 1150)], color="ink", width=style.VECTOR)
    c.text(f(1.05, 1500), "black body, 5772 K", pos="right", color="accent")
    c.path([f(0.8, 1500), f(1.05, 1500)], color="accent", width=style.CURVE, dash="dashed")
    c.text(f(0.75, 180), f"area: {TOT:.0f} W/m$^2$", pos="right")
