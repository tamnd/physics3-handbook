"""F6, Chapter 5, fig:mcm-lab. The density of matter and the Hubble constant from DES-SN5YR.

(a) Omega_m and H0 from one ensemble of 32 walkers, every twentieth sweep after the burn-in, 2400 points, on the 20
nodes of the Hubble diagram with their covariance; the cross is Planck 2018, Omega_m = 0.315 +- 0.007 and
H0 = 67.4 +- 0.5 km/s/Mpc. (b) Four values of Omega_m with their standard deviations: Planck, the 1829 supernovae with
their own uncertainties, the lab, and DES (Omega_m = 0.352 +- 0.017). The lab numbers from sims/F6/mcmc/out.
"""
import math

import numpy as np

from _f6_05 import SUMMARY, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PTS = table("lab-points.csv")
LAB = SUMMARY["lab"]
PLANCK = (0.315, 0.007, 67.4, 0.5)
DES = (0.352, 0.017)
ROWS = [("Planck", PLANCK[0], PLANCK[1]), ("1829 SNe", LAB["diag_om"], LAB["diag_sd_om"]),
        ("this lab", LAB["om"], LAB["sd_om"]), ("DES", DES[0], DES[1])]
assert len(PTS["om"]) == 2400 and LAB["nodes"] == 20 and LAB["diag_supernovae"] == 1829
assert abs(LAB["om"] - 0.3529) < 5e-5 and abs(LAB["sd_om"] - 0.0168) < 5e-5 and abs(LAB["H0"] - 71.63) < 0.005
assert abs(LAB["sd_om"] / LAB["diag_sd_om"] - 1.47) < 0.005
assert abs((LAB["om"] - PLANCK[0]) / math.hypot(LAB["sd_om"], PLANCK[1]) - 2.1) < 0.05
assert abs(np.corrcoef(PTS["om"], PTS["H0"])[0, 1] - LAB["r_om_H0"]) < 0.06
assert abs(PTS["om"].mean() - LAB["om"]) < 0.002 and abs(PTS["H0"].mean() - LAB["H0"]) < 0.1
assert PTS["om"].min() > 0.27 and PTS["om"].max() < 0.43 and PTS["H0"].min() > 66 and PTS["H0"].max() < 76

ALT = ("Two graphs. (a) A map of the Hubble constant, from 66 to 76 km/s/Mpc, against the density of matter, from "
       "0.27 to 0.43: a grey cloud of points centred near 0.35 and 71.6, tilted slightly down to the right, and a "
       "small cross at 0.315 and 67.4 below and left of the cloud. (b) Four horizontal error bars of the density of "
       "matter on an axis from 0.29 to 0.39: Planck at 0.315, short; the 1829 supernovae at 0.364; this lab at "
       "0.353 and DES at 0.352, both wider and almost the same.")


@figure("f6-05-lab", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def lab(a, b):
    f = ph.Frame(a, (0.27, 0.43), (66, 76), box=(0, 0, 2.3, 1.9))
    f.axes("\\Omega_m", "H_0", "", "km/s/Mpc", xticks=[0.3, 0.35, 0.4], yticks=[68, 72, 76], grid=False, over=0.1)
    for om, h in zip(PTS["om"], PTS["H0"]):
        f.point(float(om), float(h), r=0.35, color="muted")
    f.errorbars([PLANCK[0]], [PLANCK[2]], yerr=[PLANCK[3]], xerr=[PLANCK[1]], color="accent")
    a.text(f(PLANCK[0], PLANCK[2]) + (0.08, -0.12), "Planck", pos="right", size="footnotesize", color="accent")
    a.caption = "the posterior"
    g = ph.Frame(b, (0.29, 0.39), (0.4, 4.6), box=(0, 0, 2.3, 1.9))
    g.axes("\\Omega_m", "", "", "", xticks=[0.3, 0.34, 0.38], yticks=[], grid=False, over=0.1)
    for i, (name, m, s) in enumerate(ROWS):
        y = 4 - i
        g.errorbars([m], [y], xerr=[s], color="accent" if name == "this lab" else "ink")
        b.text(g(m, y) + (0, 0.1), name, pos="above", size="footnotesize")
    b.caption = "four values of $\\Omega_m$"
