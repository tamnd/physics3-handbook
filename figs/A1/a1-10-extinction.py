"""A1, Chapter 10, fig:mwy-extinction. Dust dims blue light more than red: the extinction law and what it does to
the light of a star.

(a) The extinction A at the wavelength lambda, in units of the extinction A_V in the V band, from the law of
Cardelli, Clayton and Mathis (cardelli1989, equations 2 and 3, with R_V = 3.1), for lambda from 0.3 to 2.4
micrometres. The dots mark the usual bands at their mean wavelengths: U 0.365, B 0.44, V 0.55, R 0.70, I 0.90,
J 1.25, H 1.65 and K 2.2 micrometres. B is dimmed 1.32 times as much as V, K only 0.11 times as much.
(b) The light of a star like the Sun, of surface temperature 6000 K (the Planck law, per unit wavelength), alone
and seen through dust of A_V = 2 magnitudes: each wavelength is dimmed by the factor 10^(-0.4 A). Each curve is drawn
in units of its own peak, so that the change of shape shows: the peak moves from 0.49 to 0.84 micrometres, and the
star looks redder as well as fainter (at the peak of the dimmed light it is 2.7 times fainter).
The program checks these numbers.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_10 import ccm, legend

BANDS = [("U", 0.365), ("B", 0.44), ("V", 0.55), ("R", 0.70), ("I", 0.90), ("J", 1.25), ("H", 1.65), ("K", 2.2)]
T_STAR, A_V = 6000.0, 2.0
H, C, KB = 6.62607015e-34, 2.99792458e8, 1.380649e-23

LAM = np.linspace(0.3, 2.4, 421)                       # micrometres
A_REL = np.array([ccm(1 / x) for x in LAM])


def planck(lam_um: float) -> float:
    """The Planck law per unit wavelength at lam_um micrometres, for T_STAR, in arbitrary units."""
    lam = lam_um * 1e-6
    return 1 / (lam ** 5 * (math.exp(H * C / (lam * KB * T_STAR)) - 1))


F0 = np.array([planck(x) for x in LAM])
F1 = F0 * 10 ** (-0.4 * A_V * A_REL)
assert round(ccm(1 / 0.44), 2) == 1.32 and round(ccm(1 / 2.2), 2) == 0.11 and abs(ccm(1 / 0.55) - 1) < 0.01
assert abs(LAM[F0.argmax()] - 0.485) < 0.006 and abs(LAM[F1.argmax()] - 0.84) < 0.006
assert round(F0[F1.argmax()] / F1.max(), 1) == 2.7

ALT = ("Two panels. Left: the dimming by dust at each wavelength, in units of the dimming in the V band, against "
       "wavelength from 0.3 to 2.4 micrometres. The curve falls from about 1.6 in the ultraviolet to about 0.1 in "
       "the infrared. Dots on it mark the bands U, B, V, R, I, J, H and K; V sits at 1, B a little higher, K near "
       "0.1. Right: the light of a star like the Sun against wavelength, a curve with its peak at about 0.5 "
       "micrometres, and the same light seen through 2 magnitudes of dust, each curve scaled to its own peak. "
       "Through the dust the blue end is cut down and the peak moves to about 0.85 micrometres, in the red.")


@figure("a1-10-extinction", size=(FULL, 2.3), aspect="auto", alt=ALT)
def extinction(c):
    f = ph.Frame(c, (0.3, 2.4), (0, 1.8), box=(0, 0, 4.0, 3.0))
    f.axes(r"\lambda\;(\mu\mathrm{m})", r"A/A_V", xticks=[0.5, 1.0, 1.5, 2.0], yticks=[0, 0.5, 1.0, 1.5],
           grid=False, over=(0.2, 0.15))
    f.curve((LAM, A_REL), color="accent", width=style.CURVE)
    for name, lam in BANDS:
        a = ccm(1 / lam)
        c.point(f(lam, a), color="ink", r=1.8)
        c.text(f(lam, a), name, pos="above right" if name not in ("U",) else "right", gap=2)
    c.text((-0.6, 3.5), "(a)", pos="right", gap=0)

    g = ph.Frame(c, (0.3, 2.4), (0, 1.1), box=(5.6, 0, 9.6, 3.0))
    g.axes(r"\lambda\;(\mu\mathrm{m})", "", xticks=[0.5, 1.0, 1.5, 2.0], yticks=[], grid=False, over=(0.2, 0.15))
    g.curve((LAM, F0 / F0.max()), color="ink", width=style.CURVE)
    g.curve((LAM, F1 / F1.max()), color="accent", width=style.CURVE)
    c.text(g(0.3, 1.1) + (0, 0.2), "light of the star, each curve to its peak", pos="right", gap=4)
    legend(c, g(1.45, 0.95), [("no dust", "ink", "solid", style.CURVE),
                              (r"$A_V = 2$", "accent", "solid", style.CURVE)], step=0.4, length=0.45)
    c.text((5.0, 3.5), "(b)", pos="right", gap=0)
