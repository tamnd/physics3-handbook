"""A1, Chapter 5, fig:spc-exr-binary. The figure of exr:spc-binary: simulated radial velocities of the two stars of a
model double star over 8 days, with their error bars, and the model curves.

The model: two stars on circular orbits seen edge on, the period P = 4.0 d, the speed of the barycentre along the line
of sight gamma = +12 km/s, and the speeds of the stars on their orbits K_A = 55 km/s and K_B = 110 km/s, star B a half
period behind star A. The readings are simulated: the model at 16 times spread over 8 days, plus a reading error from a
normal distribution of 3 km/s (numpy default_rng(5)), rounded to whole km/s. The error bars are 3 km/s. The program
checks the numbers of the solution: the mass ratio K_B / K_A = 2, the size of the relative orbit 0.0607 au, the total
mass 1.86 solar masses, and the largest gap between the two H-alpha lines, 0.361 nm.
"""

import math

import numpy as np

import _a1_05 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

P, GAMMA, KA, KB, SIG = 4.0, 12.0, 55.0, 110.0, 3.0
AU_KM, YR_D = 1.495978707e8, 365.25
rng = np.random.default_rng(5)
T = np.sort(rng.uniform(0.0, 8.0, 16))
VA = np.round(GAMMA + KA * np.sin(2 * math.pi * T / P) + rng.normal(0.0, SIG, 16))
VB = np.round(GAMMA - KB * np.sin(2 * math.pi * T / P) + rng.normal(0.0, SIG, 16))
A_AU = (KA + KB) * P * 86400 / (2 * math.pi) / AU_KM
M_TOT = A_AU ** 3 / (P / YR_D) ** 2
GAP = k.H_ALPHA * (KA + KB) / k.C_KMS
assert KB / KA == 2 and round(A_AU, 4) == 0.0607 and round(M_TOT, 2) == 1.86 and round(GAP, 3) == 0.361

ALT = ("A graph of radial velocity in km/s, from -120 to +140, against the time in days from 0 to 8. Two sets of "
       "points with error bars follow two smooth waves of period 4 days around a dashed line at +12 km/s. The waves "
       "are opposite: when one is up, the other is down. Star A swings between about -43 and +67 km/s; star B swings "
       "twice as far, between about -98 and +122 km/s.")


@figure("a1-05-exr-binary", size=(FULL, 2.4), aspect="auto", alt=ALT)
def exr_binary(c):
    x0, x1, y0, y1 = 0.0, 8.0, -120.0, 140.0
    ph.plot_frame(c, x0, x1, y0, y1, x="t", xunit="d", y=r"v_\mathrm{r}", yunit="km/s",
                  xticks=list(range(0, 9)), yticks=[-100, -50, 0, 50, 100])
    f = ph.Frame(c, (x0, x1), (y0, y1))
    c.path([f(x0, GAMMA), f(x1, GAMMA)], color="muted", width=0.6, dash="dashed")
    tt = np.linspace(x0, x1, 401)
    f.curve((tt, GAMMA + KA * np.sin(2 * math.pi * tt / P)), color="series1", width=0.7)
    f.curve((tt, GAMMA - KB * np.sin(2 * math.pi * tt / P)), color="series2", width=0.7, dash="dashed")
    f.errorbars(T, VA, yerr=SIG, color="series1", r=1.8)
    f.errorbars(T, VB, yerr=SIG, color="series2", r=1.8, hollow=True)
    k.legend(c, f(8.25, 125.0), [("star A", "series1", "solid", 0.7), ("star B", "series2", "dashed", 0.7)],
             28.0, 0.45)
