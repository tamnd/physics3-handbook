"""F3, Chapter 4, fig:mul-prem-mass. Where the mass and the moment of inertia of PREM sit.

The data are data/F3/prem/extract: prem-profile.csv (the density and the mass inside r every 10 km) for the curves, and
prem-density.csv (the polynomials of the 13 shells, in g/cm^3 against x = r/R) for the exact integrals. With
R = 6371 km the polynomials give M = 4 pi R^3 int rho x^2 dx = 5.97318e24 kg and I = (8 pi/3) R^5 int rho x^4 dx
= 8.02020e37 kg m^2; the trapezoid rule on the 10 km table agrees to 1e-6 and 3e-6 (asserted). (a) The mass inside r
as a fraction of M, from the mass_inside_kg column (solid), and (r/R)^3 for a uniform ball (dashed); at the boundary of
the core, r = 3480 km = 0.546 R, PREM has 0.325 and the uniform ball 0.163 (accent marks, asserted). (b) 4 pi r^2 rho
and (8 pi/3) r^4 rho, each divided by its integral over r/R from 0 to 1 (solid, black and grey); the core (shaded) holds
32.47 percent of M and 11.38 percent of I (asserted from the polynomials). The mass integrand peaks at the top of the
lower mantle, 5701 km, and the moment integrand just under the crust, 6346.6 km (asserted).
"""

import csv
import math
import os

import numpy as np

from phb.figlib import BACK, FULL, figure, style, tint
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "F3", "prem", "extract")


def rows(name):
    with open(os.path.join(EXTRACT, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


PROF = rows("prem-profile.csv")
R_KM = np.array([float(w["r_km"]) for w in PROF])
RHO = np.array([float(w["density_kg_m3"]) for w in PROF])
MASS = np.array([float(w["mass_inside_kg"]) for w in PROF])
R = 6371.0
RC = 3480.0
X = R_KM / R


def integrals(rmax=R):
    """M and I of the shells of prem-density.csv inside rmax, from the exact integrals of the polynomials."""
    m = i = 0.0
    for w in rows("prem-density.csv"):
        r0, r1 = float(w["r_inner_km"]), float(w["r_outer_km"])
        if r1 > rmax:
            continue
        p = np.polynomial.Polynomial([1000 * float(w[k]) for k in ("c0_g_cm3", "c1_g_cm3", "c2_g_cm3", "c3_g_cm3")])
        pm = (p * np.polynomial.Polynomial([0, 0, 1])).integ()
        pi = (p * np.polynomial.Polynomial([0, 0, 0, 0, 1])).integ()
        m += 4 * math.pi * (R * 1e3) ** 3 * (pm(r1 / R) - pm(r0 / R))
        i += 8 * math.pi / 3 * (R * 1e3) ** 5 * (pi(r1 / R) - pi(r0 / R))
    return m, i


M, I = integrals()
MC, IC = integrals(RC)
assert round(M / 1e24, 5) == 5.97318 and round(I / 1e37, 5) == 8.02020 and MASS[-1] == 5.97318e24
assert round(100 * MC / M, 2) == 32.47 and round(100 * IC / I, 2) == 11.38
FM, FI = X ** 2 * RHO, X ** 4 * RHO
NM, NI = np.trapezoid(FM, X), np.trapezoid(FI, X)
assert abs(4 * math.pi * (R * 1e3) ** 3 * NM / M - 1) < 1e-6
assert abs(8 * math.pi / 3 * (R * 1e3) ** 5 * NI / I - 1) < 3e-6
FM, FI = FM / NM, FI / NI
assert R_KM[np.argmax(FM)] == 5701.0 and R_KM[np.argmax(FI)] == 6346.6
Q = RC / R
KC = int(np.flatnonzero(R_KM == RC)[0])
INSIDE = MASS / MASS[-1]
assert round(Q, 3) == 0.546 and round(INSIDE[KC], 3) == 0.325 and round(Q ** 3, 3) == 0.163

ALT = ("(a) The mass inside the radius r, as a fraction of the mass M of the Earth, against r over R from 0 to 1. "
       "The solid PREM curve rises steeply through the core and reaches 0.325 at the boundary of the core, r = "
       "0.546 R; the dashed curve of a uniform ball, r over R cubed, is only 0.163 there. Both reach 1 at the "
       "surface. Accent marks show the two values at 0.546. (b) The two integrands, 4 pi r squared rho for the mass "
       "(black) and 8 pi over 3 r to the fourth rho for the moment of inertia (grey), each divided by its integral, "
       "against r over R. The core, r over R below 0.546, is shaded grey; it holds 32 percent of the mass but only "
       "11 percent of the moment of inertia. The mass integrand peaks at the top of the lower mantle, and the moment "
       "integrand just under the crust, at more than 3.")


@figure("f3-04-prem-mass", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def mass(a, b):
    f = ph.Frame(a, (0, 1), (0, 1), box=(0, 0, 3.6, 3.2))
    f.axes("r/R", "m(r)/M", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 0.25, 0.5, 0.75, 1.0], over=0.25)
    f.curve((X, INSIDE), color="ink", width=style.CURVE)
    f.curve(lambda x: x ** 3, 0, 1, color="ink", width=style.VECTOR, dash="dashed")
    a.segment(f(Q, 0), f(Q, INSIDE[KC]), color="accent", width=style.CONSTR, dash="dashed")
    for y in (INSIDE[KC], Q ** 3):
        f.point(Q, y, color="accent", r=2.2)
    a.label(f(Q, INSIDE[KC]), f"{INSIDE[KC]:.3f}", pos="left", color="accent", gap=4)
    a.label(f(Q, Q ** 3), f"{Q ** 3:.3f}", pos="right", color="accent", gap=4)
    a.text(f(0.3, 0.5), "PREM", pos="center", size="footnotesize")
    a.text(f(0.9, 0.28), "uniform", pos="center", size="footnotesize")
    a.caption = "the mass inside $r$"

    g = ph.Frame(b, (0, 1), (0, 4), box=(0, 0, 3.6, 3.2))
    b.path([g(0, 0), g(Q, 0), g(Q, 4), g(0, 4)], color=None, closed=True, fill=tint("ink", 0.86), layer=BACK)
    g.axes("r/R", "", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 1, 2, 3, 4], over=0.25)
    g.curve((X, FM), color="ink", width=style.CURVE)
    g.curve((X, FI), color="muted", width=style.CURVE)
    b.label(g(0.3, 0.9), "4\\pi r^2\\rho", pos="above left", gap=2)
    b.label(g(0.72, 3.25), "\\tfrac{8\\pi}{3} r^4\\rho", pos="left", color="mutedtext", gap=2)
    b.text(g(Q / 2, 3.3), f"core: {100 * MC / M:.0f}\\% of $M$", pos="center", size="footnotesize")
    b.text(g(Q / 2, 2.7), f"core: {100 * IC / I:.0f}\\% of $I$", pos="center", size="footnotesize")
    b.caption = "the integrands, each of unit area"
