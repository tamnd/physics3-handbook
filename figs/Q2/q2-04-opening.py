"""Q2, Chapter 4, fig:qho-opening. The band of carbon monoxide at 300 K, computed from the constants of
data/Q2/nist-co-levels. A line starts at the level n = 0 and the rotation J and ends at n = 1 and J + 1 or J - 1. Its
strength is taken as the wave number times max(J, J') times exp(-E_J/kT), scaled to 1 for the strongest line.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import CO, KB, LEVELS, QE, WAVE  # noqa: E402

(G1, B1), (_, B0) = LEVELS[1], LEVELS[0]


def turn(b, j):
    return b * j * (j + 1) - CO["D_e"] * (j * (j + 1)) ** 2


LINES = []
for j in range(41):
    for k in (j - 1, j + 1):
        if k >= 0:
            nu = G1 + turn(B1, k) - turn(B0, j)
            LINES.append((nu, nu * max(j, k) * math.exp(-turn(B0, j) * WAVE * QE / (KB * 300))))
TOP = max(s for _, s in LINES)
LINES = [(nu, s / TOP) for nu, s in LINES if s / TOP > 0.004]
R0, P1 = min(nu for nu, _ in LINES if nu > G1), max(nu for nu, _ in LINES if nu < G1)
assert (f"{G1:.1f}", f"{R0:.1f}", f"{P1:.1f}") == ("2143.3", "2147.1", "2139.4")
ALT = ("Absorption against the wave number from 2020 to 2260 per centimetre. About fifty thin upright lines stand "
       "side by side, about 4 apart. They form two hills with a gap between them at 2143. The left hill is highest "
       "near 2116, the right hill near 2173. An arrow points into the gap.")


@figure("q2-04-opening", size=(FULL, 2.8), alt=ALT)
def opening(c):
    g = ph.Frame(c, (2020, 2260), (0, 1.3), box=(0, 0, 9.4, 4.4))
    g.axes(r"1/\lambda", "", r"\mathrm{cm}^{-1}", "", xticks=[2050, 2100, 2150, 2200, 2250], yticks=[],
           over=(0.2, 0.0))
    c.text(g(2020, 1.24), "absorption", pos="right", size="footnotesize", gap=6)
    for nu, s in LINES:
        c.segment(g(nu, 0), g(nu, s), color="accent", width=style.VECTOR)
    c.arrow(g(G1, 1.1), g(G1, 0.04), color="ink", width=style.VECTOR)
    c.text(g(G1, 1.1), r"$2143\,\mathrm{cm}^{-1}$", pos="above", size="footnotesize")
