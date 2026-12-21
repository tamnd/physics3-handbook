"""F3, Chapter 4, fig:mul-earth-layers. The two-layer Earth at a fixed mass (ex:mul-two-layer).

A core of radius r_c and uniform density rho_c in a mantle of uniform density rho_m, with the mean density fixed at
5513 kg/m^3 and R = 6371.0 km: rho_m = (5513 - rho_c q^3)/(1 - q^3) and beta = 0.4 (rho_m + (rho_c - rho_m) q^5)/5513,
q = r_c/R. With r_c = 3480 km (q = 0.5462) the measured beta = 0.3307 gives Delta rho = 8.35e3, rho_c = 12505 and
rho_m = 4152 kg/m^3, a core 3.0 times as dense as the mantle with 0.370 of the mass (asserted). (a) The density
against r/R: the two-layer step (accent) and PREM from data/F3/prem/extract/prem-profile.csv (grey). (b) beta against
rho_c from 5513 to 16000 kg/m^3: 0.4 at rho_c = 5513, and rho_m, beta = 5028.8, 0.3753 at 8000; 4639.4, 0.3555 at
10000; 4151.6, 0.3307 at 12505; 3665.8, 0.3060 at 15000; 3471.1, 0.2961 at 16000 (asserted). The accent line is the
measured 0.3307, crossed at 12505 kg/m^3; the grey tick is the mean density of the PREM core, 10987 kg/m^3 (the mass
inside 3480 km in the file over the volume, asserted).
"""

import csv
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE = os.path.join(HERE, "..", "..", "data", "F3", "prem", "extract", "prem-profile.csv")


def profile():
    """The rows of prem-profile.csv: r in km, the density in kg/m^3, the mass inside r in kg."""
    with open(PROFILE, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    return (np.array([float(w["r_km"]) for w in rows]), np.array([float(w["density_kg_m3"]) for w in rows]),
            np.array([float(w["mass_inside_kg"]) for w in rows]))


R_KM, RHO, MASS = profile()
R, RC, RHOBAR, BETA = 6371.0, 3480.0, 5513.0, 0.3307
Q = RC / R


def mantle(rc):
    return (RHOBAR - rc * Q ** 3) / (1 - Q ** 3)


def beta(rc):
    rm = mantle(rc)
    return 0.4 * (rm + (rc - rm) * Q ** 5) / RHOBAR


DRHO = RHOBAR * (1 - 5 * BETA / 2) / (Q ** 3 - Q ** 5)
RHOM = RHOBAR - DRHO * Q ** 3
RHOC = RHOM + DRHO
assert round(Q, 4) == 0.5462 and round(DRHO / 1e3, 2) == 8.35 and round(RHOM) == 4152 and round(RHOC) == 12505
assert round(RHOC / RHOM, 1) == 3.0 and round(Q ** 3 * RHOC / RHOBAR, 3) == 0.370
assert abs(beta(RHOC) - BETA) < 1e-12 and abs(beta(RHOBAR) - 0.4) < 1e-12
for rc, rm, b in ((8000, 5028.8, 0.3753), (10000, 4639.4, 0.3555), (12505, 4151.6, 0.3307),
                  (15000, 3665.8, 0.3060), (16000, 3471.1, 0.2961)):
    assert round(mantle(rc), 1) == rm and round(beta(rc), 4) == b
KC = int(np.flatnonzero(R_KM == RC)[0])
CORE = MASS[KC] / (4 / 3 * math.pi * (RC * 1e3) ** 3)
assert round(CORE) == 10987

ALT = ("(a) The density in kilograms per cubic metre against r over R from 0 to 1. A solid accent step: 12505 in the "
       "core out to r over R = 0.546, then 4152 in the mantle out to 1. The PREM profile in grey runs from 13088 at "
       "the centre down to 9903 at the core boundary, where it jumps to 5566, and falls through the mantle to about "
       "3400 near the surface. (b) The factor I over M R squared against the density of the core, from 5513 to 16000 "
       "kilograms per cubic metre, for a core of radius 3480 km. The solid curve starts at 0.4 when the core is no "
       "denser than the mean, and falls nearly in a straight line to 0.296 at 16000. A horizontal accent line marks "
       "the measured 0.3307; the curve crosses it at 12505, marked with an accent dot. A grey tick marks 10987, the "
       "mean density of the core of PREM.")


@figure("f3-04-earth-layers", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def layers(a, b):
    f = ph.Frame(a, (0, 1), (0, 14000), box=(0, 0, 3.6, 3.2))
    f.axes("r/R", "\\rho", "", "kg/m^3", xticks=[0, 0.25, 0.5, 0.75, 1.0],
           yticks=[0, 2000, 4000, 6000, 8000, 10000, 12000, 14000],
           yticklabels=["0", "", "4000", "", "8000", "", "12000", ""], over=0.25)
    f.curve((R_KM / R, RHO), color="muted", width=style.VECTOR)
    f.curve(([0, Q, Q, 1], [RHOC, RHOC, RHOM, RHOM]), color="accent", width=style.CURVE)
    a.label(f(0.4, RHOC), "\\rho_\\mathrm{c}", pos="above", color="accent", gap=3)
    a.label(f(0.8, RHOM), "\\rho_\\mathrm{m}", pos="above", color="accent", gap=3)
    a.text(f(0.2, 9500), "PREM", pos="center", size="footnotesize", color="mutedtext")
    a.caption = "the density"

    g = ph.Frame(b, (5000, 16000), (0.28, 0.42), box=(0, 0, 3.6, 3.2))
    g.axes("\\rho_\\mathrm{c}", "I/(MR^2)", "kg/m^3", "", xticks=[6000, 8000, 10000, 12000, 14000, 16000],
           xticklabels=["6000", "", "10000", "", "14000", ""], yticks=[0.28, 0.30, 0.32, 0.34, 0.36, 0.38, 0.40, 0.42],
           yticklabels=["0.28", "", "0.32", "", "0.36", "", "0.40", ""], over=0.25)
    b.segment(g(5000, BETA), g(16000, BETA), color="accent", width=style.VECTOR)
    b.label(g(16000, BETA), f"{BETA}", pos="above left", color="accent", gap=2)
    b.segment(g(CORE, 0.28), g(CORE, 0.30), color="muted", width=1.2)
    b.text(g(CORE, 0.29), "PREM core", pos="left", size="footnotesize", color="mutedtext", gap=3)
    g.curve(beta, RHOBAR, 16000, color="ink", width=style.CURVE)
    g.point(RHOBAR, 0.4, r=2.0)
    g.point(RHOC, BETA, color="accent", r=2.4)
    b.label(g(RHOC, BETA), f"{RHOC:.0f}", pos="below left", color="accent", gap=4)
    b.caption = "the factor against $\\rho_\\mathrm{c}$"
