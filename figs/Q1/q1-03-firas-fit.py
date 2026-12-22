"""Q1, Chapter 3, fig:bbr-firas-fit. Left: the residuals of the 43 FIRAS points (data/Q1/cobe-firas) from Planck's
law at the best temperature, in units of their standard uncertainties. Right: chi^2 against T - 2.725 K near the
minimum. The moving figure firas-fit lets the reader drag T.

The program does the fit of lab:bbr-firas-fit (two steps of the linearized least squares from 2.725 K) and checks
the numbers of the text: T = 2.725015 K, the standard uncertainty 7.6e-6 K, chi^2 = 45.1 at the minimum and 49.2 at
2.725 K, and 31 of the 43 residuals within one standard uncertainty.
"""

import math

from _q1_03 import H, K_B, MJY, b_nu, firas

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PTS = [(nu * 1e9, i * MJY, s * MJY, nu) for nu, i, s in firas()]


def db(nu: float, t: float) -> float:
    x = H * nu / (K_B * t)
    return b_nu(nu, t) * x * math.exp(x) / math.expm1(x) / t


def chi2(t: float) -> float:
    return sum(((i - b_nu(nu, t)) / s) ** 2 for nu, i, s, _ in PTS)


T = 2.725
for _ in range(2):
    J = [db(nu, T) for nu, _, _, _ in PTS]
    A = sum(j * j / s ** 2 for j, (_, _, s, _) in zip(J, PTS))
    T += sum(j * (i - b_nu(nu, T)) / s ** 2 for j, (nu, i, s, _) in zip(J, PTS)) / A
SIG = A ** -0.5
assert len(PTS) == 43 and f"{T:.6f}" == "2.725015" and f"{SIG:.1e}" == "7.6e-06"
assert f"{chi2(T):.1f}" == "45.1" and f"{chi2(2.725):.1f}" == "49.2"
Z = [(g, (i - b_nu(nu, T)) / s) for nu, i, s, g in PTS]
assert sum(1 for _, z in Z if abs(z) < 1) == 31 and all(abs(z) < 3 for _, z in Z)
assert f"{max(z for _, z in Z):.1f}" == "2.5" and f"{min(z for _, z in Z):.1f}" == "-2.1"
D = (T - 2.725) * 1e6                    # uK

ALT = ("Two panels. Left: a plot of the residual divided by its standard uncertainty, from minus 3 to 3, against "
       "frequency from 0 to 700 GHz, with a shaded band from minus 1 to 1. Forty-three dots scatter about 0 from "
       "68 to 639 GHz; 31 lie inside the band and 12 lie outside it, the farthest at 2.5 above and 2.1 below. Right: a plot of "
       "chi squared, from 43 to 56, against T minus 2.725 K from minus 10 to 40 micro K. A parabola has its lowest "
       "point, a dot at 15 micro K and 45.1, and a dotted horizontal line 1 above the minimum crosses the parabola "
       "at about 8 and 23 micro K.")


@figure("q1-03-firas-fit", size=(FULL, 2.5), alt=ALT)
def firas_fit(c):
    g = ph.Frame(c, (0, 700), (-3, 3), box=(0, 0, 4.4, 3.2))
    g.axes(r"\nu", r"(I - B_\nu)/\sigma", "GHz", "", xticks=[0, 200, 400, 600], yticks=[-3, -2, -1, 0, 1, 2, 3])
    c.region([g(0, -1), g(700, -1), g(700, 1), g(0, 1)], color="series3", k=0.85)
    c.segment(g(0, 0), g(700, 0), color="muted", width=style.CTRL)
    for nu, z in Z:
        g.point(nu, z, color="series1", r=1.6)
    h = ph.Frame(c, (-10, 40), (43, 56), box=(7.0, 0, 11.4, 3.2))
    h.axes(r"T - 2.725\ \mathrm{K}", r"\chi^2", "µK", "", xticks=[-10, 0, 10, 20, 30, 40],
           yticks=[44, 48, 52, 56])
    h.curve(lambda d: chi2(2.725 + d * 1e-6), -10, 40, color="series2", width=style.VECTOR)
    lo = chi2(T)
    c.segment(h(-10, lo + 1), h(40, lo + 1), color="muted", width=style.CTRL, dash="dotted")
    h.point(D, lo, color="ink", r=2.0)
    c.text(h(D, lo), "45.1", pos="below", size="footnotesize")
