"""F3, Chapter 2, fig:ser-exr-wgs84. The normal gravity of WGS 84 and its series in sin^2(phi) (@exr:ser-wgs84).

Somigliana's formula gamma = gamma_e (1 + k sin^2 phi)/sqrt(1 - e^2 sin^2 phi) with the constants of [nima2000] gives
9.7803253 m/s^2 at the equator, 9.7869780 at Hanoi (21.03 degrees), 9.8061978 at 45 degrees and gamma_p = 9.8321849378
at the pole (asserted). The series in s = sin^2 phi is gamma_e (1 + c1 s + c2 s^2 + ...) with c1 = k + e^2/2 =
0.00527904265 and c2 = k e^2/2 + 3 e^4/8 = 2.32718e-5 (asserted against a difference of the formula). (a) gamma
against phi, with dots at Hanoi and 45 degrees and no values there, which part (a) asks for. (b) The size of the error
of the first-order (solid) and second-order (dashed) series in um/s^2 on a log scale for phi from 1 to 90 degrees,
cut below 1e-3: 3.78 and 0.003 at 21.03 degrees, 14.2 and 0.019 at 30, 57.1 and 0.155 at 45, 128.6 and 0.52 at 60,
and 228.8 and 1.24 at 90 (asserted); the caption prints the values at the pole, 229 and 1.2. The accent line is
0.1 um/s^2, the resolution of a good gravimeter.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

GE, K, E2 = 9.7803253359, 0.00193185265241, 0.00669437999014
C1 = K + E2 / 2
C2 = K * E2 / 2 + 3 * E2 ** 2 / 8


def gamma(deg):
    s = math.sin(math.radians(deg)) ** 2
    return GE * (1 + K * s) / math.sqrt(1 - E2 * s)


def err(deg, order):
    """The size of the error of the series to `order` in s, in um/s^2."""
    s = math.sin(math.radians(deg)) ** 2
    approx = GE * (1 + C1 * s + (C2 * s * s if order == 2 else 0))
    return abs(gamma(deg) - approx) * 1e6


assert abs(gamma(90) - 9.8321849378) < 1e-10 and round(gamma(0), 4) == 9.7803 and round(gamma(90), 4) == 9.8322
assert round(gamma(21.03), 7) == 9.7869780 and round(gamma(45), 7) == 9.8061978
assert round(C1, 11) == 0.00527904265 and round(C2, 10) == 2.32718e-5
_h = 1e-3                                                      # c2 from the formula itself, as a check
_g = [(1 + K * s) / math.sqrt(1 - E2 * s) for s in (-_h, 0, _h)]
assert abs((_g[2] - 2 * _g[1] + _g[0]) / (2 * _h * _h) - C2) < 1e-9
TABLE = {21.03: (3.78, 0.003), 30: (14.2, 0.019), 45: (57.1, 0.155), 60: (128.6, 0.52), 90: (228.8, 1.24)}
for p, (e1, e2) in TABLE.items():                              # each to the digits printed in the spec
    assert all(round(err(p, o), len(str(w).split(".")[1])) == w for o, w in ((1, e1), (2, e2)))
assert round(err(90, 1)) == 229 and round(err(90, 2), 1) == 1.2

ALT = ("Two graphs. (a) The normal gravity gamma, in metres per second squared from 9.770 to 9.835, against the "
       "latitude phi from 0 to 90 degrees: a solid curve that rises slowly from 9.7803 at the equator, faster in "
       "the middle, and levels off at 9.8322 at the pole, like a stretched letter S. Dots mark Hanoi, at 21.03 "
       "degrees, and 45 degrees. (b) The size of the error of the series, in micrometres per second squared on a log "
       "scale from 0.001 to 1000, against the latitude from 0 to 90 degrees. The solid curve of the first-order "
       "series rises to 229 at the pole; the dashed curve of the second-order series lies two to three powers of "
       "ten lower and rises to 1.2 at the pole. A horizontal line in the accent colour at 0.1 marks the resolution "
       "of a good gravimeter; the dashed curve crosses it near 40 degrees.")


@figure("f3-02-exr-wgs84", size=(4.5, 2.5), panels=2, share=False, alt=ALT)
def wgs(a, b):
    f = ph.Frame(a, (0, 90), (9.770, 9.835), box=(0, 0, 2.0, 2.2))
    f.axes("\\varphi", "\\gamma", "^\\circ", "m/s^2", xticks=[0, 30, 60, 90], yticks=[9.78, 9.80, 9.82],
           over=0.2)
    f.curve(gamma, 0, 90, color="ink", width=style.CURVE)
    a.label(f(0, gamma(0)), "9.7803", pos="below right", gap=3)
    a.label(f(90, gamma(90)), "9.8322", pos="above left", gap=2)
    f.point(21.03, gamma(21.03), r=2.0)
    a.text(f(21.03, gamma(21.03)), "Hanoi", pos="below right", size="footnotesize", gap=4)
    f.point(45, gamma(45), r=2.0)
    a.label(f(45, gamma(45)), "45^\\circ", pos="above left", gap=3)
    a.caption = "the normal gravity"

    g = ph.Frame(b, (0, 90), (-3, 3), box=(0, 0, 2.0, 2.2))
    g.axes("\\varphi", "\\lvert\\Delta\\gamma\\rvert\\ (\\mu\\mathrm{m/s^2})", "^\\circ", "", xticks=[0, 30, 60, 90],
           yticks=[-3, -2, -1, 0, 1, 2, 3], yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1", "10", "10^{2}",
                                                        "10^{3}"], over=0.2)
    xs = np.linspace(1, 90, 357)
    for order, dash in ((1, "solid"), (2, "dashed")):
        ys = np.log10([max(err(x, order), 1e-9) for x in xs])
        keep = ys >= -3
        g.curve((xs[keep], ys[keep]), color="ink", width=style.VECTOR, dash=dash)
    b.segment(g(0, -1), g(90, -1), color="accent", width=style.VECTOR)
    b.text(g(90, -1), "gravimeter", pos="below left", size="footnotesize", gap=2)
    b.text(g(52, math.log10(err(52, 1))), "first order", pos="above left", size="footnotesize", gap=2)
    b.text(g(75, math.log10(err(75, 2))), "second order", pos="above left", size="footnotesize", gap=2)
    b.caption = "the error of the series"
