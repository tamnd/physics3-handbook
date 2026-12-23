"""Q1, Chapter 7, fig:dcy-tritium-spectrum. The beta spectrum of tritium, 3H -> 3He + e- + antineutrino, with the
allowed shape of Fermi's theory: dN/dK ~ F(Z, K) p E (Q - K)^2, with the nonrelativistic Fermi function
F = 2 pi eta / (1 - exp(-2 pi eta)), eta = Z alpha / beta, Z = 2 for the daughter helium-3. The end point Q is the
difference of the mass excesses of AME2020 (data/Q1/ame2020) by eq:dcy-q-beta. The peak is set to 1."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import rows  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the number of electrons per keV, in arbitrary units, against the kinetic energy of the electron "
       "from 0 to 20 keV. A smooth curve starts at 0.8 of its peak at zero energy and rises to a peak near 2.5 keV. "
       "It falls to zero at 18.6 keV, which is marked as the end point Q. A dashed vertical line at 5.7 keV is "
       "labelled mean. A vertical arrow at 18.6 keV is labelled one line without a neutrino.")

DELTA = {(int(r["Z"]), int(r["A"])): float(r["mass_excess_keV"]) for r in rows("ame2020", "ame2020")}
Q = DELTA[(1, 3)] - DELTA[(2, 3)]                 # keV
ME, ALPHA, ZD = 510.99895, 1 / 137.035999, 2      # m_e c^2 in keV, the fine-structure constant, Z of helium-3


def shape(k: float) -> float:
    if k <= 0 or k >= Q:
        return 0.0
    e = k + ME
    p = math.sqrt(e * e - ME * ME)
    eta = ZD * ALPHA * e / p
    return 2 * math.pi * eta / (1 - math.exp(-2 * math.pi * eta)) * p * e * (Q - k) ** 2


N = 4000
KS = [(i + 0.5) * Q / N for i in range(N)]
W = [shape(k) for k in KS]
MEAN = sum(k * w for k, w in zip(KS, W, strict=True)) / sum(W)
PEAK_K = KS[max(range(N), key=lambda i: W[i])]
TOP = max(W)
assert f"{Q:.2f}" == "18.59" and f"{MEAN:.1f}" == "5.7" and 2.3 < PEAK_K < 2.7
assert f"{W[0] / TOP:.1f}" == "0.8"        # the Coulomb pull of helium-3 keeps the spectrum up at K = 0


@figure("q1-07-tritium-spectrum", size=(WIDE, 2.4), alt=ALT)
def tritium(c):
    g = ph.Frame(c, (0, 20), (0, 1.15), box=(0, 0, 4.2, 2.6))
    g.axes("K", r"\mathrm{d}N/\mathrm{d}K", "keV", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.5, 1])
    g.curve((KS, [w / TOP for w in W]), color="series1")
    c.segment(g(MEAN, 0), g(MEAN, shape(MEAN) / TOP), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(MEAN, 0.25), "mean", pos="right")
    c.arrow(g(Q, 0), g(Q, 1.0), color="series2", width=style.VECTOR)
    c.text(g(Q, 1.0), "one line without a neutrino", pos="left", color="series2", halo=True)
    c.label(g(Q, 0.08), "Q", pos="right")
