"""M2, Chapter 4, fig:cpl-exr-avoided (exr:cpl-avoided-data). Two pendulums, a of length 1.00 m and b of length L_b,
joined by a weak spring with Omega_c^2 = 0.03 g/(1 m) = 0.2943 1/s^2. Each pendulum has Omega^2 = g/L + Omega_c^2
when the other is held still (sec:cpl-examples), and eq:cpl-avoided gives the normal frequencies f+- = omega+-/2 pi
at L_b = 0.80, 0.85, ..., 1.20 m, with a random error of 0.0005 Hz (seed 7). With no error, at L_b = 1.00 m,
f+ = 0.5132 Hz and f- = 0.4985 Hz. g = 9.81 m/s^2, as in the exercise."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of frequency in hertz, from 0.45 to 0.57, against the length L b in metres, from 0.80 to 1.20, "
       "with a grid every 0.01 hertz. Two rows of nine dots. The upper row starts near 0.565 hertz at 0.80 metres "
       "and falls, then flattens near 0.513 hertz from 1.00 metres on and ends near 0.507. The lower row starts "
       "flat near 0.505 hertz, bends down near 1.00 metres at about 0.498 hertz, and ends near 0.462 at 1.20 "
       "metres. The two rows come closest at 1.00 metres.")

G, OC2 = 9.81, 0.03 * 9.81


def freqs(Lb):
    a2, b2 = G / 1.00 + OC2, G / Lb + OC2
    m, r = (a2 + b2) / 2, math.sqrt(((a2 - b2) / 2) ** 2 + OC2 * OC2)
    return math.sqrt(m + r) / (2 * math.pi), math.sqrt(m - r) / (2 * math.pi)


@figure("m2-04-exr-avoided", size=(FULL * 0.8, 3.0), alt=ALT)
def exr_avoided(c):
    c.view(0, 8.5, 0, 6.0)
    f = ph.Frame(c, (0.78, 1.22), (0.45, 0.57), box=(1.4, 0.5, 7.4, 5.4))
    f.axes(r"L_\mathrm{b}", "f", "m", "Hz", xticks=[0.8, 0.9, 1.0, 1.1, 1.2],
           yticks=[round(0.45 + 0.01 * i, 2) for i in range(13)], xat=0.45, yat=0.78,
           xticklabels=["0.80", "0.90", "1.00", "1.10", "1.20"],
           yticklabels=[f"{0.45 + 0.01 * i:.2f}" if i % 2 == 1 else "" for i in range(13)])
    rng = np.random.default_rng(7)
    Ls = np.round(np.arange(0.80, 1.2001, 0.05), 2)
    up, lo = zip(*(freqs(L) for L in Ls), strict=True)
    up = np.array(up) + rng.normal(0, 0.0005, len(Ls))
    lo = np.array(lo) + rng.normal(0, 0.0005, len(Ls))
    for ys, name in ((up, "f_+"), (lo, "f_-")):
        for x, y in zip(Ls, ys, strict=True):
            f.point(x, y, r=2.0)
        c.label(f(Ls[-1], ys[-1]), name, pos="right", gap=4)
