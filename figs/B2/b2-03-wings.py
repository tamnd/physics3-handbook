"""B2, Chapter 3, fig:ghg-wings, Section 4 (der:ghg-wings). The model band of carbon dioxide,
kappa = kappa_0 exp(-|nu - nu_0|/l) with nu_0 = 667 cm^-1 and l = 10 cm^-1 (a model value), for kappa_0 Sigma = 1000
and for twice that. Left: kappa Sigma on a scale of logarithms; the line kappa Sigma = 1 cuts the curves at
nu_0 +- l ln(kappa_0 Sigma), half widths 69.08 and 76.01 cm^-1 (eq:ghg-black-width). Right: the radiance that leaves
in the same model, mW/(m^2 sr cm^-1) as in fig:ghg-cris: from the air at 216.65 K inside the black part and from the
ground at 288 K outside it. The two strips of width l ln 2 on each side, 2 l ln 2 = 13.86 cm^-1 in all, are shaded.
At the edges near 598 and 736 cm^-1 a strip sends out 0.271 and 0.274 W/m^2 more for each cm^-1 from 288 K than from
216.65 K, pi times the difference of the radiances; the text takes the mean, 0.273."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import planck_nu  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NU0, ELL, K1 = 667.0, 10.0, 1000.0
T_G, T_A = 288.0, 216.65
H1, H2 = ELL * math.log(K1), ELL * math.log(2 * K1)
EDGE = [math.pi * (planck_nu(n, T_G) - planck_nu(n, T_A)) / 1000 for n in (NU0 - H1, NU0 + H1)]
STRIP = 0.5 * sum(EDGE)
assert (round(H1, 2), round(H2, 2), round(2 * (H2 - H1), 2)) == (69.08, 76.01, 13.86)
assert [round(e, 3) for e in EDGE] == [0.271, 0.274] and round(NU0 - H1) == 598 and round(NU0 + H1) == 736
assert round(STRIP, 3) == 0.273 and round(2 * (H2 - H1) * STRIP, 1) == 3.8


def ks(nu: float, k: float) -> float:
    return k * math.exp(-abs(nu - NU0) / ELL)


def out(nu: float, h: float) -> float:
    return planck_nu(nu, T_A if abs(nu - NU0) < h else T_G)


ALT = ("Two graphs against the wave number in inverse centimetres, from 540 to 800. Left: kappa Sigma on a scale of "
       "logarithms from 0.1 to 10 000. Two peaked curves, solid and dashed, rise in straight lines to a point at 667 "
       "and fall again; the dashed one, for twice the gas, lies a little higher. A dotted level line at 1 cuts each "
       "curve near 598 and 736, the dashed one a little further out. Right: the radiance that leaves, in milliwatts "
       "per square metre per steradian per inverse centimetre, from 0 to 150. Outside the band it follows the upper "
       "dashed curve of 288 K, between about 115 and 135; inside, it drops to the lower dashed curve of 216.65 K, "
       "between about 36 and 50. Two narrow "
       "shaded strips at the two edges show where the cold part has widened.")


@figure("b2-03-wings", size=(5.3, 2.6), aspect="auto", alt=ALT)
def wings(c):
    xt = [550, 600, 650, 700, 750, 800]
    left = ph.Frame(c, (540, 800), (-1, 4), box=(0, 0, 3.9, 3.4))
    left.axes(r"\tilde\nu", r"\kappa\Sigma", "cm^{-1}", "", xticks=xt, yticks=[-1, 0, 1, 2, 3, 4],
              yticklabels=["0.1", "1", "10", "100", "1000", "10^4"], xticklabels=["550", "", "650", "", "750", ""],
              grid=False, over=(0.25, 0.25))
    nus = [540 + 0.5 * k for k in range(521)]
    for k, w, d in ((K1, 1.3, None), (2 * K1, 1.0, "dashed")):
        ns = [n for n in nus if ks(n, k) >= 0.1]      # the part above the floor of the scale
        left.curve((ns, [math.log10(ks(n, k)) for n in ns]), color="series1", width=w, **({"dash": d} if d else {}))
    c.path([left(540, 0), left(800, 0)], color="muted", width=0.6, dash="dotted")
    for h in (H1, H2):
        for s in (-1, 1):
            c.path([left(NU0 + s * h, -1), left(NU0 + s * h, 0)], color="muted", width=0.4, dash="dotted")
    c.label(tuple(left(NU0 + 4, math.log10(2 * K1))), r"2\Sigma", pos="right")
    c.label(tuple(left(NU0 + 10, math.log10(ks(NU0 + 10, K1)) - 0.15)), r"\Sigma", pos="left")
    right = ph.Frame(c, (540, 800), (0, 150), box=(5.7, 0, 9.6, 3.4))
    right.axes(r"\tilde\nu", "L", "cm^{-1}", r"mW/(m^2\,sr\,cm^{-1})", xticks=xt, yticks=[0, 50, 100, 150],
               xticklabels=["550", "", "650", "", "750", ""], grid=False, over=(0.25, 0.25))
    for t in (T_G, T_A):
        right.curve((nus, [planck_nu(n, t) for n in nus]), color="muted", width=0.7, dash="dashed")
    for s in (-1, 1):
        a, b = sorted((NU0 + s * H1, NU0 + s * H2))
        xs = [a + (b - a) * k / 20 for k in range(21)]
        top = [tuple(right(x, planck_nu(x, T_G))) for x in xs]
        low = [tuple(right(x, planck_nu(x, T_A))) for x in reversed(xs)]
        c.region(top + low, color="series2", k=0.55)
    right.curve((nus, [out(n, H1) for n in nus]), color="series1", width=1.3)
    c.label(tuple(right(700, planck_nu(700, T_G) + 2)), r"288\ \mathrm{K}", pos="above", color="muted")
    c.label(tuple(right(700, planck_nu(700, T_A) - 2)), r"216.65\ \mathrm{K}", pos="below", color="muted")
