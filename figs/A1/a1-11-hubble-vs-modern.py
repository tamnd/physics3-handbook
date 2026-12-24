"""A1, Chapter 11, fig:hub-hubble-modern. Hubble's 24 objects of 1929 with the distances of today. (a) The distance
of Cosmicflows-4 (tully2023, data set cf4-hubble) against Hubble's distance (hubble1929), on log scales. The dashed
line is d = r; the solid line is d = 7.3 r, the median ratio. (b) Hubble's velocities against the distances of
Cosmicflows-4, with the plain fit of the sim hubblefit, v = 51.1 d (solid), and the slope of today's law from
fig:hub-modern-law, 73.4 (dashed).

The program checks the numbers of sec:hub-hubble-law: the median ratio 7.3, the least ratio 1.4 (LMC) and the
largest 16.7 (NGC 5194), the four galaxies of Virgo at 16.7 to 17.7 Mpc, and the slope 51.1 +- 4.0 of hubblefit.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import fit_origin, hubble, hubble_cf4, sim_fit

H = hubble()
C = hubble_cf4()
assert [h["object"] for h in H] == [c["object"] for c in C]
R = np.array([h["r_mpc"] for h in H])
D = np.array([c["d_mpc"] for c in C])
V = np.array([h["v_kms"] for h in H])
RATIO = D / R
MED = float(np.median(RATIO))
assert round(MED, 1) == 7.3 and round(float(RATIO.min()), 1) == 1.4 and round(float(RATIO.max()), 1) == 16.7
assert C[int(np.argmin(RATIO))]["object"] == "LMC" and C[int(np.argmax(RATIO))]["object"] == "NGC 5194"
VIRGO = [c["d_mpc"] for c in C if c["object"] in ("NGC 4382", "NGC 4472", "NGC 4486", "NGC 4649")]
assert (round(min(VIRGO), 1), round(max(VIRGO), 1)) == (16.7, 17.7)
# the six members of the Local Group come first in the table; the factors of the others are larger
LG, FAR = RATIO[:6], RATIO[6:]
assert (round(float(LG.min()), 1), round(float(LG.max()), 1), round(float(FAR.min()), 1)) == (1.4, 3.2, 3.5)
K, EK, _ = fit_origin(D, V)
SIM = sim_fit("hubble1929-cf4", "plain")
assert (round(K, 2), round(EK, 2)) == (SIM["h"], SIM["sigma_h"]) and round(K, 1) == 51.1
MODERN = sim_fit("cf4-snia", "weighted")["h"]
assert round(MODERN, 1) == 73.4

ALT = ("Two graphs side by side. (a) The distance of today against Hubble's distance of 1929 for 24 galaxies, both "
       "in megaparsecs on log scales from 0.01 to about 30. The dots rise from the lower left to the upper right. "
       "All lie above a dashed line where the two distances are equal, the six nearest by a factor of 1.4 to 3.2 "
       "and the others by 3.5 to 17. A solid line, 7.3 times Hubble's distance, runs through the middle of the "
       "dots. (b) Hubble's velocities "
       "against the distances of today, from 0 to 20 megaparsecs. The dots scatter about a solid line from the "
       "origin of slope 51; a dashed line of slope 73 lies above it. The four galaxies of the Virgo cluster lie "
       "near 17 megaparsecs.")

LX, LY = (-2.0, 0.5), (-1.5, 1.5)


@figure("a1-11-hubble-vs-modern", size=(4.25, 2.2), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, LX, LY, box=(0.0, 0.0, 1.55, 1.75))
    f.axes("r", "d", "Mpc", "Mpc", xticks=[-2, -1, 0], xticklabels=["0.01", "0.1", "1"], yticks=[-1, 0, 1],
           yticklabels=["0.1", "1", "10"], grid=False, over=(0.1, 0.1))
    f.curve(lambda x: x, -1.5, 0.5, color="muted", width=style.CURVE, dash="dashed")
    f.curve(lambda x: x + math.log10(MED), -1.9, 0.18, color="ink", width=style.CURVE)
    for r, d in zip(R, D):
        c.point(f(math.log10(r), math.log10(d)), color="series1", r=1.7)
    c.label(f(0.2, 0.2), "d = r", pos="below right", size="footnotesize")
    c.label(f(-1.0, -1.0 + math.log10(MED)), rf"d = {MED:.1f}\,r", pos="above left", size="footnotesize")
    c.text(f(0.45, -1.4), "(a)", pos="left", size="footnotesize")
    g = ph.Frame(c, (0.0, 20.0), (-400.0, 1200.0), box=(2.35, 0.0, 3.9, 1.75))
    g.axes("d", "v", "Mpc", "km/s", xticks=[0, 10, 20], yticks=[0, 400, 800, 1200], grid=False, over=(0.1, 0.1))
    g.curve(lambda x: K * x, 0.0, 20.0, color="ink", width=style.CURVE)
    g.curve(lambda x: MODERN * x, 0.0, 16.3, color="muted", width=style.CURVE, dash="dashed")
    for d, v in zip(D, V):
        c.point(g(d, v), color="series1", r=1.7)
    c.text(g(20, -330), "(b)", pos="left", size="footnotesize")
