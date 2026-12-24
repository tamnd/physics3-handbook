"""A1, Chapter 12, fig:bbg-np-ratio. The ratio of neutrons to protons in the first minutes, against the time.

The model is that of figs/A1/_a1_12b.py: the photons cool as t = C / (kT)^2 (navas2024), the weak reactions turn
neutrons and protons into each other at the rates l_np = H (kT / 0.64 MeV)^5 and l_pn = l_np exp(-Q/kT), with
Q = 1.29333 MeV (tiesinga2021), and a free neutron decays with the mean life 878.4 s (navas2024).
- Equilibrium: n/p = exp(-Q/kT), 0.62 at 0.1 s; it falls away as the universe cools.
- Freeze-out: the rates fall below the expansion rate H at kT = 0.64 MeV (7.4e9 K), at 1.8 s; the ratio stops
  following the equilibrium and stays near 0.18, about 1/5.5.
- Then only the decay of the neutrons acts, n/p falling by about a fifth by 200 s.
- Deuterium forms at the bottleneck, when fewer than one photon per baryon can break a deuteron (fig:bbg-bottleneck):
  kT = 0.082 MeV, 9.6e8 K, at 194 s, with n/p = 1/7. The rest of the curve, dashed, is the decay with no nuclei.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import K_MEV, KT_F, Q_NP, TAU_N, bottleneck, kT_of_t, neutrons, t_of_kT

TS, RATIO = neutrons(0.01, 2000.0)
KT_D = bottleneck()
T_D, T_F = t_of_kT(KT_D), t_of_kT(KT_F)


def ratio_at(t: float) -> float:
    return float(np.exp(np.interp(math.log(t), np.log(TS), np.log(RATIO))))


R_F, R_10, R_D, R_200 = ratio_at(T_F), ratio_at(10.0), ratio_at(T_D), ratio_at(200.0)

assert abs(KT_D - 0.0824) < 0.0005 and abs(KT_D / K_MEV - 9.56e8) < 0.01e8 and abs(T_D - 193.5) < 0.5
assert abs(KT_F / K_MEV - 7.43e9) < 0.01e9 and abs(T_F - 1.84) < 0.01
assert abs(R_D - 1 / 7) < 0.002 and abs(R_10 - 0.184) < 0.001 and abs(R_200 - 0.1417) < 0.001
assert abs(ratio_at(0.1) - math.exp(-Q_NP / float(kT_of_t(0.1)))) < 0.002       # still in equilibrium at 0.1 s
assert abs(ratio_at(T_D) / (1 + ratio_at(T_D)) / (ratio_at(30) / (1 + ratio_at(30)))
           - math.exp(-(T_D - 30) / TAU_N)) < 0.01                               # only the decay after 30 s

X0, X1, Y0, Y1 = -1.0, 3.0, math.log10(0.05), 0.0
BOX = (0, 0, 4.0, 2.2)
ALT = ("A graph of the ratio of neutrons to protons, on a scale of powers of ten from 0.05 to 1, against the time "
       "from 0.1 to 1000 seconds, also on a scale of powers of ten. A dashed curve, the equilibrium, starts near 0.6 "
       "at 0.1 second and falls steeply as the universe cools. The solid curve of the ratio follows it at first, "
       "leaves it at freeze-out, near 2 seconds, and levels off near 0.18. From about 30 seconds the decay of "
       "the neutrons bends it slowly down. A dot marks the moment deuterium forms, near 190 seconds, where the "
       "ratio is 1/7. A dashed line goes on from there to show the decay if no nuclei formed.")


@figure("a1-12-np-ratio", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def np_ratio(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=BOX)
    yt = [0.05, 0.1, 0.2, 0.5, 1]
    f.axes("t", "n/p", "s", "", xticks=[-1, 0, 1, 2, 3], xticklabels=["0.1", "1", "10", "100", "1000"],
           yticks=[math.log10(v) for v in yt], yticklabels=["0.05", "0.1", "0.2", "0.5", "1"], over=(0.2, 0.15))
    lt = np.log10(TS)
    lr = np.log10(RATIO)
    eq = np.log10(np.exp(-Q_NP / kT_of_t(TS)))
    keep = (lt >= X0) & (eq >= Y0)
    f.curve((lt[keep], eq[keep]), color="ink", dash="dashed", width=style.CURVE)
    c.text(f(0.2, math.log10(0.075)), "equilibrium", pos="left", gap=3)
    on = (lt >= X0) & (TS <= T_D)
    f.curve((np.append(lt[on], math.log10(T_D)), np.append(lr[on], math.log10(R_D))), color="accent",
            width=style.CURVE)
    off = (TS >= T_D) & (lt <= X1)
    f.curve((lt[off], lr[off]), color="accent", dash="dashed", width=style.CTRL)
    c.text(f(2.36, math.log10(0.175)), "decay only", pos="right", gap=2, color="accent")
    lf = math.log10(T_F)
    c.path([f(lf, Y0), f(lf, Y1)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(lf, math.log10(0.8)), "freeze-out", pos="right", gap=3, color="muted")
    ld = math.log10(T_D)
    c.path([f(ld, Y0), f(ld, Y1)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(ld, math.log10(0.8)), "deuterium forms", pos="left", gap=3, color="muted")
    c.point(f(ld, math.log10(R_D)), color="accent", r=2.0)
    c.label(f(ld, math.log10(R_D)), r"\tfrac{1}{7}", pos="below left", gap=2, color="accent")
