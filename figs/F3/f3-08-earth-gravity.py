"""F3, Chapter 8, fig:ith-earth-gravity. The gravity inside the Earth: a uniform Earth and PREM.

By Gauss's law for gravity, a body with spherical symmetry has g(r) = G M(r)/r^2, with M(r) the mass inside r. For a
uniform Earth, M(r) = M (r/R)^3 and g = GM r/R^3, with GM = 3.986004e14 m^3/s^2 and R = 6371.0087714 km: a straight
line (ink) through 4.910 m/s^2 at R/2, 5.364 m/s^2 at 3480 km and 9.820 m/s^2 at the surface (asserted). For PREM,
M(r) is the column mass_inside_kg of data/F3/prem/extract/prem-profile.csv (every 10 km) and G = 6.6743e-11; the curve
(accent) is G M(r)/r^2 at the points of the table. It gives 3.62 m/s^2 at 1000 km, 6.78 at 2000 km, 9.56 at 3000 km,
its largest value 10.69 at the boundary of the core, 3480 km (mass inside 1.9396e24 kg), 10.16 at 4000 km, 9.94 at
5000 km, 9.96 at 6000 km and 9.82 at 6371 km (total mass 5.9732e24 kg); all asserted, and the largest value is
asserted to be at 3480 km. In the mantle the curve falls to a minimum of 9.94 m/s^2 at 4880 km and rises again to
10.02 m/s^2 at 5701 km (asserted: the least value of the table between 3480 and 5500 km, and the largest between
there and the surface); small accent dots mark them. A thin vertical line marks the core boundary.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "..", "data", "F3", "prem", "extract", "prem-profile.csv"), newline="",
          encoding="utf-8") as fh:
    PROF = list(csv.DictReader(fh))
R_KM = np.array([float(w["r_km"]) for w in PROF])
MASS = np.array([float(w["mass_inside_kg"]) for w in PROF])
G, GM, R = 6.6743e-11, 3.986004e14, 6371.0087714e3
RC = 3480.0
G_PREM = np.where(R_KM > 0, G * MASS / np.maximum(R_KM * 1e3, 1.0) ** 2, 0.0)


def uniform(r_km):
    return GM * r_km * 1e3 / R ** 3


def prem(r_km):
    k = int(np.flatnonzero(R_KM == r_km)[0])
    return float(G_PREM[k])


assert round(GM / R ** 2, 3) == 9.820 and round(uniform(R / 2e3), 3) == 4.910 and round(uniform(RC), 3) == 5.364
for r, g in ((1000, 3.62), (2000, 6.78), (3000, 9.56), (3480, 10.69), (4000, 10.16), (5000, 9.94), (6000, 9.96),
             (6371, 9.82)):
    assert round(prem(r), 2) == g, (r, prem(r))
KC = int(np.flatnonzero(R_KM == RC)[0])
assert abs(MASS[KC] / 1e24 - 1.9396) < 6e-5 and abs(MASS[-1] / 1e24 - 5.9732) < 5e-5
assert R_KM[int(np.argmax(G_PREM))] == RC
GMAX = prem(RC)
LOW = (R_KM > RC) & (R_KM < 5500)                 # the dip in the lower mantle
KMIN = int(np.flatnonzero(LOW)[np.argmin(G_PREM[LOW])])
HIGH = (R_KM > R_KM[KMIN]) & (R_KM <= 6371)       # the rise after the dip, out to the surface
KMAX = int(np.flatnonzero(HIGH)[np.argmax(G_PREM[HIGH])])
assert R_KM[KMIN] == 4880.0 and round(G_PREM[KMIN], 2) == 9.94
assert R_KM[KMAX] == 5701.0 and round(G_PREM[KMAX], 2) == 10.02

ALT = ("A graph of the gravity g in metres per second squared against the distance r from the centre of the Earth, "
       "from 0 to 6371 kilometres. A straight line for a uniform Earth rises from 0 at the centre to 9.82 at the "
       "surface. The accent curve for PREM rises much faster through the core, reaches its largest value, 10.69, at "
       "the boundary of the core at 3480 kilometres, marked by a thin vertical line, then falls to a minimum of 9.94 "
       "near 4880 kilometres, rises again to 10.02 near 5700 kilometres, and ends at 9.82 at the surface, where "
       "the two lines meet.")


@figure("f3-08-earth-gravity", size=(4.2, 2.5), alt=ALT)
def earth_gravity(c):
    f = ph.Frame(c, (0, 6371), (0, 12), box=(0, 0, 6.4, 3.4))
    f.axes("r", "g", "km", "m/s^2", xticks=[0, 1000, 2000, 3000, 4000, 5000, 6000], yticks=[0, 2, 4, 6, 8, 10, 12],
           over=0.3)
    c.path([f(RC, 0), f(RC, 12)], color="muted", width=style.CONSTR)
    f.curve(uniform, 0, R / 1e3 if R / 1e3 <= 6371 else 6371, color="ink", width=style.VECTOR)
    f.curve((R_KM, G_PREM), color="accent", width=style.CURVE)
    f.point(RC, GMAX, color="accent", r=2.2)
    f.point(6371, prem(6371), r=2.0)
    f.point(R_KM[KMIN], G_PREM[KMIN], color="accent", r=1.6)
    f.point(R_KM[KMAX], G_PREM[KMAX], color="accent", r=1.6)
    c.label(f(R_KM[KMIN], G_PREM[KMIN]), f"{G_PREM[KMIN]:.2f}", pos="below", size="footnotesize", gap=3)
    c.label(f(R_KM[KMAX], G_PREM[KMAX]), f"{G_PREM[KMAX]:.2f}", pos="above", size="footnotesize", gap=3)
    c.text(f(RC, 11.5), "core boundary", pos="right", size="footnotesize", gap=3)
    c.label(f(RC, GMAX), rf"{GMAX:.2f}\,\mathrm{{m/s^2}}", pos="above left", color="accent", gap=3)
    c.label(f(6371, prem(6371)), rf"{prem(6371):.2f}", pos="above", size="footnotesize", gap=4)
    c.text(f(1500, 7.2), "PREM", pos="left", color="accent", size="footnotesize", gap=2)
    c.text(f(4600, uniform(4600)), "uniform", pos="below right", size="footnotesize", gap=3)
