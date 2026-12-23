"""A1, Chapter 7, fig:str-model. A model of the Sun: the temperature, the density, the mass inside r and the
luminosity through the sphere of radius r, each over its largest value, against the radius. The model is B16-GS98
of Vinyoles et al. (vinyoles2017), from data/A1/ssm-profile. The shaded band is the convection zone, from its base
at 0.712 R to the surface.

The program checks the numbers of the text: at the centre T = 1.56e7 K, rho = 1.51e5 kg/m^3 and P = 2.31e16 Pa;
99 percent of the luminosity is made inside 0.26 R, where the mass is about half; the hydrogen of the centre is
X = 0.35 against 0.74 at the surface; the mixed gas of the convection zone has one value of X from its base out.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_07 import ROOT, rows

PATH = os.path.join(ROOT, "data", "A1", "ssm-profile", "extract", "ssm-b16-gs98-profile.csv")
D = rows(PATH)
R = np.array([d["r_R"] for d in D])
T = np.array([d["T_K"] for d in D])
RHO = np.array([d["rho_kg_m3"] for d in D])
P = np.array([d["P_Pa"] for d in D])
M = np.array([d["m_M"] for d in D])
L = np.array([d["L_Lsun"] for d in D])
X = np.array([d["X_H1"] for d in D])
assert len(D) == 401 and R[0] == 0.0005
assert round(T[0] / 1e7, 2) == 1.56 and round(RHO[0] / 1e5, 2) == 1.51 and round(P[0] / 1e16, 2) == 2.31
L99 = float(np.interp(0.99, L / L[-1], R))
assert 0.25 <= L99 <= 0.26, L99
assert 0.45 <= float(np.interp(L99, R, M)) <= 0.52
assert round(X[0], 2) == 0.35 and round(X[-1], 2) == 0.74
BASE = 0.712                 # the base of the convection zone in this model (vinyoles2017 gives 0.7116)
assert np.ptp(X[R > BASE + 0.005]) < 1e-4 and X[R < BASE - 0.02].max() < X[-1] - 0.005

CURVES = [("T / T_\\mathrm{c}", T / T[0], "series1", "solid", 0.16, "above right"),
          ("\\rho / \\rho_\\mathrm{c}", RHO / RHO[0], "series2", "dashed", 0.32, "above right"),
          ("m / M_\\odot", M / M[-1], "series3", "dotted", 0.42, "below right"),
          ("L / L_\\odot", L / L[-1], "series4", "dash dot", 0.30, "above left")]

ALT = ("A plot against the radius from the centre to the surface of the Sun, with four curves that each run from 0 "
       "to 1. The temperature falls from its central value of 15.6 million kelvin smoothly to near 0 at the surface. "
       "The density falls much faster, to a tenth of its central value by 0.3 of the radius. The mass inside the "
       "radius rises from 0 and reaches a half near 0.26 of the radius. The luminosity rises faster still and is "
       "complete by about 0.26 of the radius. A shaded band from 0.71 of the radius to the surface marks the "
       "convection zone.")


@figure("a1-07-model", size=(FULL, 2.5), aspect="auto", alt=ALT)
def model(c):
    f = ph.Frame(c, (0.0, 1.0), (0.0, 1.0), box=(0, 0, 5.0, 2.6))
    c.region([f(BASE, 0), f(1.0, 0), f(1.0, 1.0), f(BASE, 1.0)], color="muted", k=0.85)
    c.text(f((BASE + 1) / 2, 0.93), "convection zone", pos="center")
    f.axes(r"r / R_\odot", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 0.25, 0.5, 0.75, 1.0], grid=False)
    for name, y, col, dash, at, pos in CURVES:
        pts = f.curve((R, y), color=col, dash=dash, width=style.CURVE)
        c.label(f(at, float(np.interp(at, R, y))), name, pos=pos, color=col, gap=2.5)
    assert len(pts) == 401
