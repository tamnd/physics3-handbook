"""A1, Chapter 6, fig:dst-exr-hyades-data. The data of exr:dst-hyades-data: the parallaxes of the 12 brightest members
of the Hyades with five-parameter solutions in Gaia DR3, with their error bars, in the order of the table.

The stars are those of data/A1/gaia-dr3-hyades with astrometric_params_solved = 31, sorted by G. The program checks the
table of the exercise and the numbers of its solution: the mean 20.78 mas, the standard deviation 1.30 mas, the
uncertainty of the mean 0.37 mas, and the distance 48.1 +- 0.9 pc.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

STARS = sorted([s for s in k.hyades() if s["astrometric_params_solved"] == 31], key=lambda s: s["phot_g_mean_mag"])[:12]
P = np.round([s["parallax"] for s in STARS], 2)
E = np.round([s["parallax_error"] for s in STARS], 2)
TABLE_P = [20.91, 18.39, 21.62, 20.72, 21.09, 20.63, 22.47, 21.49, 18.77, 21.87, 19.40, 21.98]
TABLE_E = [0.16, 0.18, 0.10, 0.09, 0.12, 0.09, 0.08, 0.07, 0.20, 0.07, 0.07, 0.06]
assert P.tolist() == TABLE_P and E.tolist() == TABLE_E
MEAN, SD = P.mean(), P.std(ddof=1)
SEM = SD / math.sqrt(12)
assert round(MEAN, 2) == 20.78 and round(SD, 2) == 1.30 and round(SEM, 2) == 0.37
assert round(1000 / MEAN, 1) == 48.1 and round(1000 / MEAN * SEM / MEAN, 1) == 0.9

ALT = ("A graph of 12 parallaxes in milliarcseconds, from 18 to 23, against the number of the star from 1 to 12. Each "
       "dot has an error bar of 0.06 to 0.2 mas, so short that most are hidden by the dot. The dots scatter between "
       "18.4 and 22.5 mas, most of them between 20.6 and 22.0 mas, with three lower ones near 18.4, 18.8 and 19.4 mas.")


@figure("a1-06-exr-hyades-data", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def exr_hyades_data(c):
    x0, x1, y0, y1 = 0.0, 13.0, 18.0, 23.0
    ph.plot_frame(c, x0, x1, y0, y1, x="", y=r"\varpi", yunit="mas", xticks=list(range(1, 13)),
                  yticks=[18, 19, 20, 21, 22, 23])
    c.text(((x0 + x1) / 2, y0), "star", pos="below", gap=13)
    ph.errorbars(c, np.arange(1, 13), P, yerr=E, color="accent", r=1.8)
