"""F3, Chapter 8, fig:ith-exr-two-layer. The gravity inside an Earth of two uniform layers (exr:ith-core-planet).

A core of radius r_c = 3.48e6 m and mass M_c = 1.940e24 kg (PREM) inside a uniform mantle, with GM = 3.986004e14
m^3/s^2, R = 6.3710087714e6 m and G = 6.6743e-11 (constants.yaml). Then M = GM/G = 5.972e24 kg, rho_c = M_c/(4/3 pi
r_c^3) = 10990 kg/m^3 and rho_m = (M - M_c)/(4/3 pi (R^3 - r_c^3)) = 4447 kg/m^3. By Gauss's law for gravity
g(r) = G M_enc(r)/r^2, with M_enc = rho_c 4/3 pi r^3 in the core and M_c + rho_m 4/3 pi (r^3 - r_c^3) in the mantle
(accent): a straight line up to 10.69 m/s^2 at 3480 km, a fall to the minimum 9.30 m/s^2 at 4987 km, and a rise to
9.82 m/s^2 at the surface. The minimum is where r^3 = 2 (M_c - 4/3 pi rho_m r_c^3)/(4/3 pi rho_m), found here both
from that formula and as the least value of g on a grid of 1 km. The dashed ink line is the uniform Earth g = GM r/R^3,
up to 9.82 m/s^2 at the surface. A thin vertical line marks the core. Asserted: rho_c = 10990 +- 10; rho_m = 4447 +- 5;
g(r_c) = 10.69; the minimum at 4987 +- 3 km with g = 9.30 (to 0.01); g(R) = 9.820; at the minimum the mean density
inside is rho_bar = (3/2) rho_m = 6671 kg/m^3, so that rho_m = (2/3) rho_bar there and dg/dr = 4 pi G (rho - 2/3
rho_bar) = 0 (asserted by central differences). Also asserted, as the solution prints them: the core volume 1.765e20
m^3, the mantle mass 4.032e24 kg in 9.07e20 m^3, rho_m/rho_c = 0.40 < 2/3. For part (d) the program reads PREM from
data/F3/prem/extract/prem-profile.csv (not drawn; it is fig:ith-earth-gravity) and checks the numbers of the solution:
g = 10.69 m/s^2 at the core, the minimum 9.94 m/s^2 near 4880 km, 10.02 m/s^2 at the top of the lower mantle, and the
density 5567 kg/m^3 at the bottom of the mantle.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

G, GM, R = 6.67430e-11, 3.986004e14, 6.3710087714e6
RC, MC = 3.48e6, 1.940e24
M = GM / G
RHO_C = MC / (4 / 3 * math.pi * RC ** 3)
RHO_M = (M - MC) / (4 / 3 * math.pi * (R ** 3 - RC ** 3))


def menc(r):
    return RHO_C * 4 / 3 * math.pi * r ** 3 if r <= RC else MC + RHO_M * 4 / 3 * math.pi * (r ** 3 - RC ** 3)


def g(r):
    """The gravity in m/s^2 at the distance r (m) from the centre of the model Earth."""
    return G * menc(r) / r ** 2 if r > 0 else 0.0


def uniform(r):
    return GM * r / R ** 3


R_MIN = (2 * (MC - 4 / 3 * math.pi * RHO_M * RC ** 3) / (4 / 3 * math.pi * RHO_M)) ** (1 / 3)
_grid = np.arange(3481e3, 6371e3, 1e3)
_k = int(np.argmin([g(r) for r in _grid]))
RHO_BAR = menc(R_MIN) / (4 / 3 * math.pi * R_MIN ** 3)

assert round(M / 1e24, 3) == 5.972
assert abs(RHO_C - 10990) <= 10 and abs(RHO_M - 4447) <= 5
assert round(g(RC), 2) == 10.69
assert abs(R_MIN / 1e3 - 4987) <= 3 and abs(_grid[_k] - R_MIN) <= 1e3 and round(g(R_MIN), 2) == 9.30
assert round(g(R), 3) == 9.820 and round(uniform(R), 3) == 9.820
assert round(RHO_BAR) == 6671 and abs(RHO_M - 2 / 3 * RHO_BAR) < 1e-9 * RHO_M
assert abs(g(R_MIN + 10) - g(R_MIN - 10)) / 20 < 1e-9
assert round(4 / 3 * math.pi * RC ** 3 / 1e20, 3) == 1.765 and round((M - MC) / 1e24, 3) == 4.032
assert round(4 / 3 * math.pi * (R ** 3 - RC ** 3) / 1e20, 2) == 9.07 and round(RHO_M / RHO_C, 2) == 0.40 < 2 / 3

_here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_here, "..", "..", "data", "F3", "prem", "extract", "prem-profile.csv"), newline="",
          encoding="utf-8") as _fh:
    _prof = list(csv.DictReader(_fh))
_rk = np.array([float(w["r_km"]) for w in _prof])
_gp = np.where(_rk > 0, G * np.array([float(w["mass_inside_kg"]) for w in _prof]) / np.maximum(_rk * 1e3, 1.0) ** 2, 0)
_low = np.flatnonzero((_rk > 3480) & (_rk < 5500))
_kmin = int(_low[np.argmin(_gp[_low])])
_high = np.flatnonzero((_rk > _rk[_kmin]) & (_rk <= 6371))
assert round(float(_gp[_rk == 3480][0]), 2) == round(g(RC), 2) == 10.69
assert _rk[_kmin] == 4880 and round(float(_gp[_kmin]), 2) == 9.94 and round(float(_gp[_high].max()), 2) == 10.02
assert abs(float(_prof[int(np.flatnonzero(_rk == 3480)[-1])]["density_kg_m3"]) - 5567) < 1

ALT = ("A graph of the gravity g, in metres per second squared from 0 to 11, against the distance r from the centre "
       "of a model Earth of two uniform layers, from 0 to 6371 kilometres. The accent curve rises in a straight line "
       "to 10.69 at the core boundary, at 3480 kilometres, marked by a thin vertical line. In the mantle it falls to "
       "a minimum of 9.30 at 4987 kilometres, marked by a dot, and rises to 9.82 at the surface. A dashed line for a "
       "uniform Earth rises straight from 0 at the centre to 9.82 at the surface, where the two meet.")


@figure("f3-08-exr-two-layer", size=(4.2, 2.5), alt=ALT)
def exr_two_layer(c):
    f = ph.Frame(c, (0, 6371), (0, 11), box=(0, 0, 6.4, 3.4))
    f.axes("r", "g", "km", "m/s^2", xticks=[0, 1000, 2000, 3000, 4000, 5000, 6000], yticks=[0, 2, 4, 6, 8, 10],
           over=0.3)
    c.path([f(RC / 1e3, 0), f(RC / 1e3, 11)], color="muted", width=style.CONSTR)
    c.text(f(RC / 1e3, 1.0), "core", pos="left", size="footnotesize", gap=3)
    f.curve(lambda x: uniform(x * 1e3), 0, R / 1e3, n=2, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda x: g(x * 1e3), 0, RC / 1e3, n=2)
    f.curve(lambda x: g(x * 1e3), RC / 1e3, R / 1e3, n=400)
    f.point(RC / 1e3, g(RC), color="accent", r=2.0)
    c.label(f(RC / 1e3, g(RC)), f"{g(RC):.2f}", pos="above left", color="accent", size="footnotesize", gap=3)
    f.point(R_MIN / 1e3, g(R_MIN), color="accent", r=2.2)
    c.text(f(R_MIN / 1e3, g(R_MIN)), f"${g(R_MIN):.2f}$ m/s$^2$ at ${R_MIN / 1e3:.0f}$ km", pos="below",
           color="accent", size="footnotesize", gap=4)
    f.point(R / 1e3, g(R), r=2.0)
    c.label(f(R / 1e3, g(R)), f"{g(R):.2f}", pos="right", size="footnotesize", gap=4)
    c.text(f(1500, uniform(1500e3)), "uniform", pos="below right", size="footnotesize", gap=3)
    c.text(f(1700, g(1700e3)), "two layers", pos="above left", color="accent", size="footnotesize", gap=3)
