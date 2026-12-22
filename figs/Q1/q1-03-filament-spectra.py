"""Q1, Chapter 3, fig:bbr-filament-spectra. Simulated readings of the phone spectrometer of Chapter 1 at the settings
4, 5 and 6 of the lab, at five wavelengths, with the model spectra (Planck's law times the response of the camera)
for the temperatures from the resistance, each scaled to its points. Right: the logarithm of the ratio of two
spectra against 1/lambda, with the least-squares lines; the slope of the line of 6 over 4 is 0.8836 um.
"""

import math

from _q1_03 import b_lambda
from _q1_03b import LAMS, LR, S4, S5, S6, camera_response, ratio_fit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SETS = [("4", S4, LR[3]["T"], "series1"), ("5", S5, LR[4]["T"], "series2"), ("6", S6, LR[5]["T"], "series4")]


def model(lam, t):
    return b_lambda(lam * 1e-9, t) * camera_response(lam)


def scale(s, t):
    m = [model(lam, t) for lam in LAMS]
    return sum(a * b for a, b in zip(s, m)) / sum(b * b for b in m)


FITS = {"6": ratio_fit(S6), "5": ratio_fit(S5)}
assert f"{FITS['6'][1]:.4f}" == "0.8836" and f"{FITS['5'][1]:.4f}" == "0.6214"

ALT = ("Two panels. Left: a plot of the reading in counts, from 0 to 1600, against wavelength from 400 to 700 "
       "nm. A legend names three curves setting 4, 5 and 6. Each rises from near 0 at 410 nm to a top near 630 "
       "nm and falls steeply to near 0 at 690 nm. Five points lie on each curve at 450, 500, 550, 600 and 650 "
       "nm. The curve of setting 5 is the highest, with its top near 1560; the curves of 6 and 4 have their tops "
       "near 1240 and 1210. Right: a plot of the logarithm of the ratio, from minus 0.2 to 0.8, against 1 over "
       "the wavelength from 1.5 to 2.3 per micrometre. Two rows of five points rise to the right on straight "
       "lines, labelled 6/4, from 0 to 0.6, and 5/4, from 0.23 to 0.65.")


@figure("q1-03-filament-spectra", size=(FULL, 2.5), alt=ALT)
def filament_spectra(c):
    g = ph.Frame(c, (400, 700), (0, 1600), box=(0, 0, 4.6, 3.2))
    g.axes(r"\lambda", "N", "nm", "", xticks=[400, 500, 600, 700], yticks=[0, 400, 800, 1200, 1600])
    for name, s, t, col in SETS:
        k = scale(s, t)
        g.curve(lambda lam, t=t, k=k: k * model(lam, t), 405, 695, color=col, width=style.VECTOR)
        for lam, v in zip(LAMS, s):
            g.point(lam, v, color=col, r=1.8)
    for i, (name, _, _, col) in enumerate(SETS):
        y = 1500 - 170 * i
        c.segment(g(415, y), g(450, y), color=col, width=style.VECTOR)
        c.text(g(455, y), "setting " + name, pos="right", size="footnotesize", color=col)
    h = ph.Frame(c, (1.5, 2.3), (-0.2, 0.8), box=(6.8, 0, 11.4, 3.2))
    h.axes(r"1/\lambda\;(\mu\mathrm{m}^{-1})", r"\ln\,\mathrm{ratio}", "", "", xticks=[1.6, 1.8, 2.0, 2.2],
           yticks=[-0.2, 0, 0.2, 0.4, 0.6, 0.8])
    inv = [1000 / lam for lam in LAMS]
    for (name, s, col), lab in (((("6", S6, "series4")), "6/4"), ((("5", S5, "series2")), "5/4")):
        a, b, _ = FITS[name]
        h.curve(lambda u, a=a, b=b: a + b * u, 1.5, 2.3, color=col, width=style.VECTOR)
        for u, v4, v in zip(inv, S4, s):
            h.point(u, math.log(v / v4), color=col, r=1.8)
        c.text(h(1.64, a + b * 1.64), lab, pos="above left", size="footnotesize", color=col)
