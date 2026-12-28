"""Q1, Chapter 11, fig:dbw-wavelength-momentum. The de Broglie wavelength lambda = h/p of eq:dbw-de-broglie on
logarithmic axes, p from 1e-28 to 10 kg m/s. The dots: an electron accelerated through 54 V (p = sqrt(2 m e V),
lambda = 0.167 nm); a neutron at 293 K with the most probable speed sqrt(2kT/m) = 2.20 km/s (0.180 nm); a C60
molecule (60 x 12.011 u) at 220 m/s (2.5 pm); a baseball of 0.145 kg at 40 m/s (1.1e-34 m). The grey band runs from
0.1 to 0.5 nm, the spacings of atoms in a crystal. The dots of the electron and the neutron nearly coincide, so
their labels stand one above the other. The program checks the four wavelengths.
"""

import math

from _q1_01 import E, H, K_B, M_E, M_U

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph on logarithmic axes of the wavelength in metres, from 10 to the minus 36 to 10 to the minus 4, "
       "against the momentum in kilogram metres per second, from 10 to the minus 28 to 10 to the 0. A straight line "
       "falls from upper left to lower right. Dots on the line mark an electron at 54 eV, 0.167 nm, a neutron at "
       "room temperature, 0.180 nm, a C60 molecule at 220 metres per second, 2.5 pm, and a baseball at 40 metres "
       "per second, 1.1 times 10 to the minus 34 m. A grey horizontal band from 0.1 to 0.5 nm is labelled spacing "
       "of atoms in a crystal.")

M_N = 1.67492750056e-27
P_E = math.sqrt(2 * M_E * E * 54)
P_N = M_N * math.sqrt(2 * K_B * 293 / M_N)
P_C60 = 60 * 12.011 * M_U * 220
P_BALL = 0.145 * 40
LAM = [H / p for p in (P_E, P_N, P_C60, P_BALL)]
assert round(LAM[0] * 1e9, 3) == 0.167 and round(LAM[1] * 1e9, 3) == 0.180
assert round(math.sqrt(2 * K_B * 293 / M_N), -2) == 2200
assert round(LAM[2] * 1e12, 1) == 2.5 and round(LAM[3] * 1e34, 1) == 1.1
X0, X1, Y0, Y1 = -28, 1, -36, -4


@figure("q1-11-wavelength-momentum", size=(FULL, 2.6), alt=ALT)
def wavelength_momentum(c):
    g = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 5.4, 2.4))
    xt = list(range(-28, 1, 4))
    yt = list(range(-36, -3, 4))
    g.axes("p", r"\lambda", r"kg\,m/s", "m", xticks=xt, yticks=yt, xticklabels=[f"10^{{{k}}}" for k in xt],
           yticklabels=[f"10^{{{k}}}" for k in yt], grid=False)
    lo, hi = math.log10(1e-10), math.log10(5e-10)
    c.region([g(X0, lo), g(X1, lo), g(X1, hi), g(X0, hi)], color="muted", k=0.8)
    c.text(g(-5.5, hi), "spacing of atoms in a crystal", pos="above", size="footnotesize", gap=2)
    lh = math.log10(H)
    g.curve(lambda x: lh - x, X0, X1, color="accent", width=style.CURVE)
    names = ("electron, 54 eV", "neutron, 293 K", "C60, 220 m/s", "baseball, 40 m/s")
    where = ("above right", "above right", "below left", "left")
    lift = (2.3, 0, 0, 0)
    for p, lam, name, pos, up in zip((P_E, P_N, P_C60, P_BALL), LAM, names, where, lift, strict=True):
        g.point(math.log10(p), math.log10(lam), color="ink")
        c.text(g(math.log10(p), math.log10(lam) + up), name, pos=pos, size="footnotesize", gap=4)
