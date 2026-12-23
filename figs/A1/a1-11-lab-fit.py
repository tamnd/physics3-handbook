"""A1, Chapter 11, fig:hub-lab-fit. The Hubble law of lab:hub-sdss: the velocity cz from the heliocentric redshift
of SDSS against the supernova distance of Cosmicflows-4 (tully2023) for the 11 galaxies of the data set
sdss-galaxies, with the output residuals-lab.csv and fits.csv of the sim hubblefit. (a) The velocities with the
errors of the distances, and the weighted fit through the origin, v = 69.68 d (error 1.24). (b) The residuals
v - 69.68 d, with bars of 69.68 times the error of the distance. The band is the spread of 300 km/s that the fit
allows for the peculiar velocities of the galaxies.

The program checks the numbers of the text: 11 galaxies from 44.9 to 240.2 Mpc, the weighted slope and its error,
chi^2 = 6.9 for 10 degrees of freedom, the plain fit 70.21 (error 0.93), the Hubble time 14.0 billion years, the
residuals from -729 to +1004 km/s, and NGC 4332 with -364 km/s, 12 percent of its fitted velocity.
"""

import numpy as np

from phb.figlib import BACK, figure, style
from phb.figlib import physics as ph

from _a1_11 import C_KMS, fit_origin, lab_galaxies, sim_fit, sim_residuals

R = sim_residuals("lab")
D = np.array([r["d_mpc"] for r in R])
ED = np.array([r["e_d_mpc"] for r in R])
V = np.array([r["v_kms"] for r in R])
RES = np.array([r["residual_kms"] for r in R])
W = sim_fit("lab", "weighted")
P = sim_fit("lab", "plain")
assert len(D) == 11 and (D.min(), D.max()) == (44.9, 240.2)
assert (W["h"], W["sigma_h"], W["chi2"], W["dof"], P["h"], P["sigma_h"]) == (69.68, 1.24, 6.9, 10, 70.21, 0.93)
assert round(W["hubble_time_gyr"], 1) == 14.0 and (RES.min(), RES.max()) == (-729, 1004)
assert round(fit_origin(D, V)[0], 2) == P["h"]
assert all(abs(g["z_sdss"] * C_KMS - v) < 0.5 for g, v in zip(lab_galaxies(), V))
N4332 = R[0]
assert N4332["name"] == "NGC4332" and N4332["residual_kms"] == -364
assert round(-N4332["residual_kms"] / N4332["v_fit_kms"], 2) == 0.12
H = W["h"]
PEC = W["pec_kms"]

ALT = ("Two graphs against distance from 0 to 260 megaparsecs. (a) Velocity from 0 to 18 000 kilometres per second: "
       "11 dots with short horizontal error bars lie close to a straight line from the origin with a slope of "
       "69.68, from 2800 kilometres per second at 45 megaparsecs to 17 000 at 240. (b) The residuals from the line, "
       "from minus 2000 to plus 2000 kilometres per second, with vertical bars, about a light band of plus and "
       "minus 300. The dots scatter on both sides of zero, from minus 729 to plus 1004, with no trend along the "
       "distance.")


@figure("a1-11-lab-fit", size=(4.25, 3.6), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, (0.0, 260.0), (0.0, 18000.0), box=(0.0, 1.75, 3.6, 3.3))
    f.axes("", "v", "", "km/s", xticks=[0, 50, 100, 150, 200, 250], yticks=[0, 5000, 10000, 15000],
           yticklabels=["0", "5000", r"10\,000", r"15\,000"], grid=False, over=(0.12, 0.1))
    c.path([f(0, 0), f(260, H * 260)], color="ink", width=style.CURVE)
    f.errorbars(D, V, xerr=ED, color="series1", r=1.9, cap=2.0)
    c.label(f(150, 13500), rf"v = {H:.2f}\,d", pos="left", size="footnotesize")
    c.text(f(0, 18000) + (0.0, 0.25), "(a)", pos="right", gap=0, size="footnotesize")

    g = ph.Frame(c, (0.0, 260.0), (-2000.0, 2000.0), box=(0.0, 0.0, 3.6, 1.05))
    g.axes("d", r"v - H d", "Mpc", "km/s", xticks=[0, 50, 100, 150, 200, 250], yticks=[-1000, 0, 1000],
           grid=False, over=(0.12, 0.1), xat=-2000.0)
    c.region([g(0, -PEC), g(260, -PEC), g(260, PEC), g(0, PEC)], color="series1", k=0.85)
    c.path([g(0, 0), g(260, 0)], color="muted", width=style.GRID, layer=BACK)
    g.errorbars(D, RES, yerr=H * ED, color="series1", r=1.9, cap=2.0)
    c.text(g(D[0], RES[0]), "NGC 4332", pos="below right", gap=3, size="footnotesize")
    c.text(g(0, 2000) + (0.0, 0.25), "(b)", pos="right", gap=0, size="footnotesize")
