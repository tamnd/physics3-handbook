"""F3, Chapter 4, fig:mul-prem-density. The density of the Earth against the distance from the centre in PREM.

The data are data/F3/prem/extract/prem-profile.csv (Dziewonski and Anderson 1981): the density every 10 km, with both
values at each boundary, so that the jumps are vertical steps. The density is 13088.5 kg/m^3 at the centre, 12763.6
and 12166.3 at the inner-core boundary (1221.5 km), 9903.4 and 5566.5 at the boundary of the core (3480 km, the
largest jump, in the accent) and 1020 in the ocean (asserted). The main layers are shaded in alternating light greys:
inner core, outer core, lower mantle (to 5701 km), transition zone (to 6151 km), upper mantle (to 6346.6 km) and
crust and ocean. The dashed line is the mean density M/(4/3 pi R^3) = 5514 kg/m^3, with M = 5.97318e24 kg, the mass
inside 6371 km in the file (asserted).
"""

import csv
import math
import os

import numpy as np

from phb.figlib import BACK, FULL, figure, style, tint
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
R = 6371.0


def jump(r):
    """The two densities listed at the boundary r (below, above)."""
    k = np.flatnonzero(R_KM == r)
    assert len(k) == 2
    return RHO[k[0]], RHO[k[1]]


assert R_KM[0] == 0 and RHO[0] == 13088.5 and R_KM[-1] == R and RHO[-1] == 1020.0
assert jump(1221.5) == (12763.6, 12166.3) and jump(3480.0) == (9903.4, 5566.5)
STEPS = [r for r in np.unique(R_KM) if np.count_nonzero(R_KM == r) == 2]
assert max(STEPS, key=lambda r: jump(r)[0] - jump(r)[1]) == 3480.0
M = MASS[-1]
assert M == 5.97318e24
MEAN = M / (4 / 3 * math.pi * (R * 1e3) ** 3)
assert round(MEAN) == 5514

LAYERS = (("inner core", 0.0, 1221.5), ("outer core", 1221.5, 3480.0), ("lower mantle", 3480.0, 5701.0),
          ("transition zone", 5701.0, 6151.0), ("upper mantle", 6151.0, 6346.6), ("crust", 6346.6, 6371.0))
for _, r0, r1 in LAYERS[1:]:
    assert r0 in STEPS

ALT = ("A graph of the density in kilograms per cubic metre, from 0 to 14000, against the distance r from the centre "
       "of the Earth, from 0 to 6371 km. Bands of alternating light grey mark the inner core, the outer core, the "
       "lower mantle, the transition zone, the upper mantle and the crust. The density is 13088.5 at the centre and "
       "falls slowly to 12763.6 at 1221.5 km, drops a little to 12166.3 in the liquid outer core and falls to 9903 "
       "at 3480 km. There the largest jump, in the accent colour, drops it to 5566. Through the mantle it falls to "
       "about 4400, then in steps through the transition zone to about 3400 in the upper mantle, 2900 in the crust "
       "and 1020 in the ocean. A dashed horizontal line marks the mean density, 5514.")


@figure("f3-04-prem-density", size=(FULL, 2.6), alt=ALT)
def density(c):
    f = ph.Frame(c, (0, R), (0, 14000), box=(0, 0, 10.6, 5.0))
    for k, (name, r0, r1) in enumerate(LAYERS):
        c.path([f(r0, 0), f(r1, 0), f(r1, 14000), f(r0, 14000)], color=None, closed=True,
               fill=tint("ink", 0.9 if k % 2 == 0 else 0.95), layer=BACK)
    f.axes("r", "\\rho", "km", "kg/m^3", xticks=[0, 1000, 2000, 3000, 4000, 5000, 6000],
           yticks=[0, 2000, 4000, 6000, 8000, 10000, 12000, 14000], grid=False, over=0.3)
    f.curve((R_KM, RHO), color="ink", width=style.CURVE)
    hi, lo = jump(3480.0)
    c.segment(f(3480, hi), f(3480, lo), color="accent", width=1.8)
    c.label(f(3480, hi), f"{hi:.0f}", pos="right", color="accent", gap=3)
    c.label(f(3480, 4650), f"{lo:.0f}", pos="left", color="accent", gap=3)
    c.segment(f(0, MEAN), f(R, MEAN), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(2400, MEAN), f"mean {MEAN:.0f}", pos="above", size="footnotesize", gap=2)
    for name, r0, r1 in LAYERS[:3]:
        c.text(f((r0 + r1) / 2, 1200), name, pos="center", size="footnotesize")
    for (name, r0, r1), y in zip(LAYERS[3:], (8300, 10300, 12300)):
        x = (r0 + r1) / 2
        c.segment(f(x, 4600 if name == "transition zone" else 3700), f(x, y), color="muted", width=style.CONSTR)
        c.text(f(x, y), name, pos="left", size="footnotesize", gap=2)
