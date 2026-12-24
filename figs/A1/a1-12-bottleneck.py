"""A1, Chapter 12, fig:bbg-bottleneck. The deuterium bottleneck: the photons energetic enough to break a deuteron,
for each baryon, against the temperature, which falls to the right.

There are 1/eta = 1.6e9 photons for each baryon, eta = 6.1e-10 (planck2020). The fraction of the photons of
black-body radiation at the temperature kT with an energy above B is the integral from B/kT to infinity of
u^2 / (e^u - 1) du over 2 zeta(3), close to (x^2 + 2x + 2) e^-x / (2 zeta(3)) with x = B/kT. With the binding energy
of the deuteron, B = 2.2246 MeV (tiesinga2021), the photons above B per baryon are
    N(kT) = above(B / kT) / eta     (figs/A1/_a1_12b.py),
8.7e8 at kT = 1 MeV, and one at kT = 0.082 MeV, T = 9.6e8 K, 194 s after the Big Bang by the clock of the radiation
era, t = 1.32 s (MeV/kT)^2 (navas2024). Above that temperature each deuteron that forms is broken at once; below
it deuterium survives, and the making of helium can start.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import B_D, ETA, K_MEV, ZETA3, bottleneck, kT_of_t, splitters, t_of_kT

KT_D = bottleneck()
T_D = t_of_kT(KT_D)
KT_HI, KT_LO = 1.0, 0.05
KTS = np.geomspace(KT_HI, KT_LO, 301)
N = np.array([splitters(k) for k in KTS])

assert abs(1 / ETA - 1.64e9) < 0.01e9 and abs(N[0] - 8.7e8) < 0.1e8
assert abs(KT_D - 0.0824) < 0.0005 and abs(KT_D / K_MEV - 9.56e8) < 0.01e8 and abs(T_D - 193.5) < 0.5
x = B_D / KT_D
assert abs((x * x + 2 * x + 2) * math.exp(-x) / (2 * ZETA3) / ETA - 1) < 1e-6 and abs(x - 27.0) < 0.1
assert np.all(np.diff(N) < 0) and -8 < math.log10(N[-1]) < -7

X0, X1, Y0, Y1 = 0.0, -math.log10(KT_LO), -8.0, 10.0
BOX = (0, 0, 4.0, 2.1)
ALT = ("A graph of the number of photons with enough energy to break a deuteron, more than 2.22 MeV, for each "
       "nucleon, on a scale of powers of ten from 10^-8 to 10^9, against the temperature kT, from 1 MeV on the left "
       "down to 0.05 MeV on the right, with the time in seconds along the top. The curve starts near a billion "
       "at 1 MeV, about one second, and falls ever more steeply. It crosses one photon per nucleon at kT = 0.082 "
       "MeV, a temperature of 9.6 × 10^8 kelvin, about 190 seconds after the Big Bang, marked by a dot. To the "
       "left deuterons are broken as fast as they form; to the right deuterium survives.")


def xk(kT: float) -> float:
    return -math.log10(kT)


@figure("a1-12-bottleneck", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def bottleneck_fig(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=BOX)
    kt = [1, 0.5, 0.2, 0.1, 0.05]
    f.axes("kT", "", "MeV", "", xticks=[xk(k) for k in kt], xticklabels=["1", "0.5", "0.2", "0.1", "0.05"],
           yticks=[-6, -3, 0, 3, 6, 9], yticklabels=["10^{-6}", "10^{-3}", "1", "10^{3}", "10^{6}", "10^{9}"],
           over=(0.2, 0.15))
    c.text(f(0.04, 4.4), "photons above 2.22 MeV", pos="right", gap=0)
    c.text(f(0.04, 3.0), "for each nucleon", pos="right", gap=0)
    for t in (1, 3, 10, 30, 100, 300):
        kT = float(kT_of_t(t))
        c.tick(f(xk(kT), Y1), (0, 1))
        c.label(f(xk(kT), Y1), f"{t}", pos="above", size="footnotesize", gap=2.6)
    c.path([f(X0, Y1), f(X1, Y1)], color="ink", width=style.AXIS)
    c.label(f(X1, Y1) + (0.2, 0), r"t\;(\mathrm{s})", pos="right", gap=3)
    f.curve((np.array([xk(k) for k in KTS]), np.log10(N)), color="accent", width=style.CURVE)
    c.path([f(X0, 0), f(X1, 0)], color="muted", width=style.CONSTR, dash="dashed")
    xd = xk(KT_D)
    c.path([f(xd, Y0), f(xd, Y1)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(xd, 0), color="accent", r=2.0)
    c.label(f(xd, 2.5), r"kT = 0.082\ \mathrm{MeV}", pos="right", gap=4, color="accent")
    c.label(f(xd, 1.0), r"T = 9.6 \times 10^{8}\ \mathrm{K}", pos="right", gap=4, color="accent")
    c.text(f(0.55, -4.5), "deuterons broken", pos="left", gap=0)
    c.text(f(0.55, -5.9), "as they form", pos="left", gap=0)
    c.text(f(xd, 6.0), "deuterium survives", pos="right", gap=4)
