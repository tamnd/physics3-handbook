"""E1, Chapter 9, fig:mmt-curie. Curie's law for oxygen gas at a fixed number of molecules per volume, n = 2.50e25
m^-3 (a sealed bottle filled at 1 atm and 20 C). (a) chi_m = mu_0 n m^2/(3 k_B T) with the moment m = 2.83 mu_B of
an O2 molecule, against T from 100 K to 400 K; the dot is the measured value 1.9e-6 at 293 K (Griffiths, Table 6.1).
(b) 1/chi_m against T: a straight line through the origin, the form in which Curie tested his law. The curve and the
line are the law; the only data point is the one dot (assert: the law gives 1.78e-6 at 293 K, 6 percent below)."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style

MU0, KB, MUB = 4e-7 * np.pi, 1.380649e-23, 9.2740101e-24
N, M = 2.50e25, 2.83 * MUB
T = np.linspace(100, 400, 120)
CHI = MU0 * N * M**2 / (3 * KB * T)
C = MU0 * N * M**2 / (3 * KB)
assert abs(C / 293 - 1.78e-6) < 0.01e-6

ALT = ("(a) A falling curve of the susceptibility of oxygen gas against temperature, from 100 to 400 kelvin, with "
       "one measured point at 293 kelvin that lies just above the curve. (b) The inverse of the susceptibility "
       "against temperature: a straight line that would pass through the origin, with the same measured point just "
       "below it.")


@figure("e1-09-curie", size=(FULL, 2.3), panels=2, alt=ALT)
def curie(a, b):
    f = Frame(a, (0, 400), (0, 6), (0, 0, 2.2, 1.6))
    f.axes(r"T\ (\mathrm{K})", r"\chi_m\ (10^{-6})", xticks=(0, 100, 200, 300, 400), yticks=(0, 2, 4, 6))
    f.curve(T, CHI * 1e6, color="accent")
    f.mark(293, 1.9, color="ink")
    a.text(f(293, 1.9), "measured", pos="above right")
    a.text(f(150, 4.6), r"$\chi_m = C/T$", pos="right", color="accent")
    a.caption = "the law"

    g = Frame(b, (0, 400), (0, 8), (0, 0, 2.2, 1.6))
    g.axes(r"T\ (\mathrm{K})", r"1/\chi_m\ (10^{5})", xticks=(0, 100, 200, 300, 400), yticks=(0, 2, 4, 6, 8))
    g.curve(np.array([0.0, 100.0]), np.array([0.0, 100 / C / 1e5]), color="accent", dash="dashed")
    g.curve(T, 1 / CHI / 1e5, color="accent")
    g.mark(293, 1 / 1.9e-6 / 1e5, color="ink")
    b.text(g(293, 1 / 1.9e-6 / 1e5), "measured", pos="below right")
    b.caption = "a straight line"
