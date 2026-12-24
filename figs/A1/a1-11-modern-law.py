"""A1, Chapter 11, fig:hub-modern-law. The Hubble law today: the velocity cz in the frame of the cosmic background
against the distance from a type Ia supernova, for the 988 galaxies of Cosmicflows-4 (tully2023) within 400 Mpc, in
the data set cf4-hubble. The bars are the errors of the distances. The line is the weighted fit through the origin of
the sim hubblefit, v = 73.39 d (error 0.17), with a spread of 300 km/s for the peculiar velocities in the weights.

The program checks the numbers of the text against the data and fits.csv of hubblefit: 988 galaxies from 4.2 to
398.7 Mpc, the slope and its error, the rms of 966 km/s, the plain fit 72.88 and the median error of the distances,
7 percent.
"""

import numpy as np

from phb.figlib import MARK, figure, style
from phb.figlib import physics as ph

from _a1_11 import cf4_snia, fit_origin, sim_fit

SN = cf4_snia()
D = np.array([r["d_mpc"] for r in SN])
ED = np.array([r["e_d_mpc"] for r in SN])
V = np.array([r["vcmb"] for r in SN])
W = sim_fit("cf4-snia", "weighted")
P = sim_fit("cf4-snia", "plain")
assert len(D) == 988 == W["n"] and (D.min(), D.max()) == (4.2, 398.7)
assert (W["h"], W["sigma_h"], W["rms_kms"], P["h"]) == (73.39, 0.17, 966, 72.88)
assert round(fit_origin(D, V)[0], 2) == P["h"]
assert round(float(np.median(ED / D)), 2) == 0.07
XR, YR = (0.0, 400.0), (0.0, 32000.0)

ALT = ("A graph of velocity, from 0 to 30 000 kilometres per second, against distance from 0 to 400 megaparsecs. "
       "About a thousand small dots with short horizontal error bars form a narrow band that rises from the origin "
       "to the upper right. The band is densest below 150 megaparsecs and thins out beyond 300. A straight line from "
       "the origin with a slope of 73 runs through the middle of the band, reaching 29 000 kilometres per second at "
       "400 megaparsecs.")


@figure("a1-11-modern-law", size=(4.25, 2.6), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, XR, YR, box=(0.0, 0.0, 3.5, 2.2))
    f.axes("d", "v", "Mpc", "km/s", xticks=[0, 100, 200, 300, 400], yticks=[0, 10000, 20000, 30000],
           yticklabels=["0", r"10\,000", r"20\,000", r"30\,000"], grid=False, over=(0.12, 0.1))
    for d, e, v in zip(D, ED, V):
        c.path([f(d - e, v), f(d + e, v)], color="light", width=style.CTRL)
    for d, v in zip(D, V):
        c.point(f(d, v), color="series1", r=0.7)
    c.path([f(0, 0), f(400, W["h"] * 400)], color="ink", width=style.CURVE, layer=MARK)
    c.label(f(150, 22000), rf"v = {W['h']:.1f}\,d", pos="left", size="footnotesize")
    c.path([f(150, 22000), f(200, W["h"] * 200 + 600)], color="ink", width=style.CTRL)
