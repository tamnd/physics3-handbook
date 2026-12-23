"""A1, Chapter 10, fig:mwy-mass-curve. The rotation curve of the Milky Way and the mass it weighs.

(a) The circular speed against the distance R from the centre. The dots with error bars are the 38 points of Eilers
et al. 2019 (eilers2019), from 5.3 to 24.8 kpc, from the red giants of Gaia and APOGEE; the small grey dots are the 49
bins of the 21 cm terminal velocities of McClure-Griffiths and Dickey 2016 (mccluregriffiths2016), turned into circular
speeds by the tangent point method with R0 = 8.2 kpc and V0 = 230 km/s, as in fig:mwy-rotation-curve. The dashed accent
curve is the speed around a point mass that gives V0 at R0: v = V0 sqrt(R0 / R), drawn where it is under 300 km/s.
(b) The mass inside R, M = v_c^2 R / G (eq:mwy-mass-inside), in units of 1e11 solar masses, from each point of Eilers
et al., with the error bars that the errors of v_c give (2 sigma_v / v_c of M). At the Sun, 230 km/s at 8.2 kpc gives
1.01e11 solar masses; at 24.8 kpc the mass is 2.27e11. A point mass would keep 1.01e11 at all R (dashed). The grey
line is the 5e10 solar masses of all the stars of the Milky Way (blandhawthorn2016): the mass inside 25 kpc is 4.5
times the mass of the stars. The outer points of Eilers et al. scatter, so M dips at 22 to 24 kpc within its errors.
"""

import math

import numpy as np

from _a1_10b import G_KPC, M_STARS, R0, V0, eilers, mass_inside, tangent_points
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ER, EV, ELO, EHI = eilers()
HR, HC = tangent_points()
EM = mass_inside(EV, ER) / 1e11
EMLO, EMHI = 2 * ELO / EV * EM, 2 * EHI / EV * EM
M_SUN = float(mass_inside(V0, R0))
R_KEP = R0 * (V0 / 300.0) ** 2           # where the point-mass curve is 300 km/s
assert len(ER) == 38 and len(HR) == 49
assert round(M_SUN / 1e11, 2) == 1.01, M_SUN
assert round(EM[-1], 2) == 2.27 and round(EM[-1] * 1e11 / M_STARS, 1) == 4.5, EM[-1]
assert abs(G_KPC * M_SUN / R0 - V0 ** 2) < 1e-6

ALT = ("Two graphs. Left: the circular speed, from 0 to 300 kilometres per second, against the distance from the "
       "centre of the Galaxy, from 0 to 26 kiloparsecs. Grey dots from the 21 centimetre line run from 2.6 to 7.5 "
       "kiloparsecs near 220 kilometres per second, and black dots with error bars from the stars of Gaia run from 5 "
       "to 25 kiloparsecs, near 230 at first and about 200 at the end. A dashed curve for a point mass passes "
       "through the Sun, at 8.2 kiloparsecs and 230 kilometres per second, and falls to 132 at 25 kiloparsecs, far "
       "below the points. Right: the mass inside the distance R, in units of 10 to the 11 solar masses, from 0 to "
       "25 kiloparsecs. It grows from 0.6 at 5 kiloparsecs through 1.0 at the Sun to about 2.3 at 25 kiloparsecs, "
       "nearly in a straight line. A dashed line at 1.0 shows the point mass, which would not grow, and a grey line "
       "at 0.5 shows the mass of all the stars.")

BA = (0.0, 0.0, 2.05, 2.2)
BB = (3.0, 0.0, 5.05, 2.2)


@figure("a1-10-mass-curve", size=(FULL, 2.5), aspect="auto", alt=ALT)
def mass_curve(c):
    f = ph.Frame(c, (0, 26), (0, 300), box=BA)
    f.axes("R", "v_c", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=[0, 5, 10, 15, 20, 25],
           yticks=[0, 100, 200, 300], over=(0.15, 0.15))
    f.curve(lambda r: V0 * math.sqrt(R0 / r), R_KEP, 25.5, color="accent", width=style.CURVE, dash="dashed")
    for r, v in zip(HR, HC):
        c.point(f(r, v), color="muted", r=1.0)
    for r, v, lo, hi in zip(ER, EV, ELO, EHI):
        c.segment(f(r, v - lo), f(r, v + hi), color="ink", width=style.CTRL)
        c.point(f(r, v), color="ink", r=1.1)
    c.point(f(R0, V0), color="ink", hollow=True, r=2.6)
    c.text(f(15.5, 240), "stars, Gaia", pos="above", gap=2)
    c.text(f(3.0, 205), "21 cm", pos="below", gap=2, color="muted")
    c.text(f(17.0, V0 * math.sqrt(R0 / 17.0)), "point mass", pos="below left", gap=2, color="accent")
    c.text(f(26, 300), "(a)", pos="left", gap=0)

    g = ph.Frame(c, (0, 26), (0, 2.6), box=BB)
    g.axes("R", r"M(<R)\;(10^{11}\,M_\odot)", r"\mathrm{kpc}", "", xticks=[0, 5, 10, 15, 20, 25],
           yticks=[0, 0.5, 1, 1.5, 2, 2.5], yticklabels=["0", "", "1", "", "2", ""], over=(0.15, 0.15))
    c.segment(g(0, M_STARS / 1e11), g(25.5, M_STARS / 1e11), color="muted", width=style.CURVE)
    c.segment(g(R_KEP, M_SUN / 1e11), g(25.5, M_SUN / 1e11), color="accent", width=style.CURVE, dash="dashed")
    for r, m, lo, hi in zip(ER, EM, EMLO, EMHI):
        c.segment(g(r, m - lo), g(r, m + hi), color="ink", width=style.CTRL)
        c.point(g(r, m), color="ink", r=1.1)
    c.point(g(R0, M_SUN / 1e11), color="ink", hollow=True, r=2.6)
    c.text(g(25.5, M_STARS / 1e11), "all the stars", pos="below left", gap=2, color="muted")
    c.text(g(10.5, M_SUN / 1e11), "point mass", pos="below right", gap=2, color="accent")
    c.text(g(26, 2.6), "(b)", pos="left", gap=0)
