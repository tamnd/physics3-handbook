"""Q1, Chapter 3, fig:bbr-three-laws. The radiance per unit wavelength of a black body at 5772 K by Planck's law,
the Rayleigh-Jeans law and Wien's law, on logarithmic axes from 0.1 um to 10 um.

The program checks the numbers of the alt text: the Planck peak 26.2 MW m^-2 sr^-1 um^-1 at 502 nm; at 0.1 um
Planck 1.8e-4 against Rayleigh-Jeans 4.8e5; at 10 um Planck 4.2e-3, Rayleigh-Jeans 4.8e-3 and Wien 9.3e-4.
"""

import math

from _q1_03 import B_WIEN, C, C2, H, K_B, T_SUN, b_lambda

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = 1e12                                   # W m^-2 sr^-1 m^-1 in one MW m^-2 sr^-1 um^-1


def planck(l_um: float) -> float:
    return b_lambda(l_um * 1e-6, T_SUN) / U


def rj(l_um: float) -> float:
    return 2 * C * K_B * T_SUN / (l_um * 1e-6) ** 4 / U


def wien(l_um: float) -> float:
    lam = l_um * 1e-6
    return 2 * H * C ** 2 / lam ** 5 * math.exp(-C2 / (lam * T_SUN)) / U


assert f"{planck(B_WIEN / T_SUN * 1e6):.1f}" == "26.2"
assert f"{planck(0.1):.1e}" == "1.8e-04" and f"{rj(0.1):.1e}" == "4.8e+05"
assert f"{planck(10):.1e}" == "4.2e-03" and f"{rj(10):.1e}" == "4.8e-03" and f"{wien(10):.1e}" == "9.3e-04"
YLO, YHI = -4.0, 6.0


def lg(f):
    """The law f on the log axes: log10 of the radiance against log10 of the wavelength in um."""
    return lambda u: math.log10(f(10 ** u))


def start(f) -> float:
    """The smallest log10 wavelength at which f is inside the plot."""
    lo, hi = -1.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lg(f)(mid) > YHI else (lo, mid)
    return hi


ALT = ("A plot on logarithmic axes of the radiance per unit wavelength, in MW per square metre per steradian per "
       "micrometre, from 10 to the minus 4 to 10 to the 6, against wavelength from 0.1 to 10 micrometres. A solid "
       "curve labelled Planck rises steeply from the lower left, has its top near 26 at 0.5 micrometre, and falls "
       "toward the lower right. A dashed straight line labelled Rayleigh-Jeans comes down from the top left, far "
       "above the Planck curve at short wavelengths, and joins it at the right end near 10 micrometres. A dotted "
       "curve labelled Wien lies on the Planck curve from the left to beyond the peak and then falls below it, to "
       "about a fifth of it at 10 micrometres.")


@figure("q1-03-three-laws", size=(FULL, 2.7), alt=ALT)
def three_laws(c):
    g = ph.Frame(c, (-1, 1), (YLO, YHI), box=(0, 0, 9.0, 3.6))
    g.axes(r"\lambda", r"B_\lambda\;(\mathrm{MW\,m^{-2}\,sr^{-1}}\,\mu\mathrm{m^{-1}})", "µm", "",
           xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"], yticks=[-4, -2, 0, 2, 4, 6],
           yticklabels=[rf"10^{{{k}}}" for k in (-4, -2, 0, 2, 4, 6)])
    g.curve(lg(rj), start(rj), 1, color="series2", width=style.VECTOR, dash="dashed")
    g.curve(lg(wien), -1, 1, color="series3", width=style.VECTOR, dash="dotted")
    g.curve(lg(planck), -1, 1, color="series1", width=style.VECTOR)
    c.text(g(-0.62, 4.2), "Rayleigh-Jeans", pos="right", size="footnotesize", color="series2")
    c.text(g(-0.5, -1.0), "Planck", pos="right", size="footnotesize", color="series1")
    c.text(g(0.97, -3.2), "Wien", pos="left", size="footnotesize", color="series3")
