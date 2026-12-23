"""A1, Chapter 12, fig:bbg-distances. Three distances of a source against its redshift z, from z = 0.01 to 1100, in
the model of Planck 2018 results VI (planck2020): H0 = 67.4 km/s/Mpc, Omega_m = 0.315, Omega_Lambda = 0.685,
Omega_r = 9.1e-5 (figs/A1/_a1_12b.py).

- The distance now (comoving): D = (c/H0) integral from a to 1 of da / (a^2 E(a)), a = 1/(1 + z). At z = 1 it is
  11.1 Gly, at z = 1090 (last scattering) 45.2 Gly; for z -> infinity it tends to 46.1 Gly, the edge of the
  observable universe today.
- The light-travel distance, c times the time the light was on its way (the lookback time): 7.95 Gly at z = 1, and
  never more than the age, 13.79 Gyr times c. The light of z = 1 left 7.95 Gyr ago, at 5.84 Gyr.
- The distance then, D / (1 + z), when the light left: 5.55 Gly at z = 1; it is largest, 5.85 Gly, at z = 1.6,
  and only 0.041 Gly (41 million light-years) at z = 1100.
The dashed lines are the Hubble distance c/H0 = 14.5 Gly and the edge of the observable universe, 46 Gly. The
program checks these numbers.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import D_HUBBLE, PLANCK, age, comoving, lookback

Z = np.geomspace(0.01, 1100, 400)
A = 1 / (1 + Z)
NOW = np.array([comoving(a) for a in A])
TRAVEL = np.array([lookback(a) for a in A])
THEN = NOW / (1 + Z)
EDGE = comoving(1e-12)
K = int(np.argmax(THEN))

assert round(D_HUBBLE, 1) == 14.5 and round(EDGE, 1) == 46.1 and round(age(PLANCK), 2) == 13.79
assert round(comoving(0.5), 1) == 11.1 and round(lookback(0.5), 1) == 7.9 and round(comoving(1 / 1091), 1) == 45.2
assert round(THEN[K], 2) == 5.85 and round(Z[K], 1) == 1.6 and round(THEN[-1], 3) == 0.041
assert np.all(TRAVEL <= NOW + 1e-12) and TRAVEL.max() < age(PLANCK)
assert abs(NOW[0] - 0.01 * D_HUBBLE) / NOW[0] < 0.01        # a small z: D = c z / H0, the Hubble law

ALT = ("A graph of distance, from 0 to 50 billion light-years, against redshift on a log scale from 0.01 to 1100. "
       "The distance now rises from almost 0 through 11 billion light-years at a redshift of 1 to 45 billion at "
       "1100, under a dashed line at 46 billion light-years, the edge of the observable universe. The "
       "light-travel distance rises with it at first, then levels off a little under 13.8 billion light-years, below "
       "a dashed line at 14.5, the Hubble distance. The distance then rises to a peak of 5.9 billion light-years "
       "at a redshift of 1.6 and falls again toward 0.")


def lz(z):
    return math.log10(z)


@figure("a1-12-distances", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def distances(c):
    f = ph.Frame(c, (-2, lz(1100)), (0, 50), box=(0, 0, 4.0, 2.5))
    f.axes("z", "D", "", "Gly", xticks=[-2, -1, 0, 1, 2, 3],
           xticklabels=["0.01", "0.1", "1", "10", "100", "1000"], yticks=[0, 10, 20, 30, 40, 50], over=(0.2, 0.15))
    for y in (D_HUBBLE, EDGE):
        c.path([f(-2, y), f(lz(1100), y)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(-1.95, EDGE), "edge of the observable universe, 46 Gly", pos="above right", gap=2, color="muted")
    c.text(f(-1.95, D_HUBBLE), r"$c/H_0 = 14.5$ Gly", pos="above right", gap=2, color="muted")
    lgz = np.log10(Z)
    f.curve((lgz, NOW), color="series1", width=style.CURVE)
    f.curve((lgz, TRAVEL), color="series2", width=style.CURVE, dash="dashed")
    f.curve((lgz, THEN), color="series3", width=style.CURVE, dash="dotted")
    c.point(f(lz(1100), NOW[-1]), color="series1", r=1.8)
    c.text(f(0.35, 22), "distance now", pos="left", gap=2, color="series1")
    c.text(f(1.9, TRAVEL[-1]), "light-travel distance", pos="below", gap=3, color="series2")
    c.text(f(1.15, 4.6), "distance then", pos="right", gap=0, color="series3")
