"""A1, Chapter 10, fig:mwy-lab-s2 (the lab of section 07). Weighing Sgr A* from the positions of S2 alone: the ellipse
on the sky, its centre C, the projected pericentre Q, the conjugate semi-diameters p and q, and the period from the
time shift that lays the record of the 1990s on that of the 2010s.

The data are the positions of S2 of gillessen2017 (Table 5, data/A1/gravity-s2). Left: the 133 VLT points (2002.3 to
2016.5). The general conic A x^2 + B xy + C y^2 + D x + E y = 1 (x the offset in right ascension, east positive, y in
declination, Sgr A* at the origin) is fitted to them by plain linear least squares. Its centre C is 83.6 mas from
Sgr A*. The line from C through Sgr A* meets the ellipse at Q, the image of the pericentre; since a projection keeps
ratios along a line, e = |C Sgr A*| / |CQ| = 83.6 / 95.5 = 0.875. p = CQ is the image of the semi-major axis and q,
the half chord through C parallel to the tangent at Q (dashed), is the image of the semi-minor axis. With
|P| = a, |Q'| = a sqrt(1 - e^2) and P.Q' = 0 for the true axes P = (p, z1), Q' = (q, z2), the true a solves
(a^2 - p^2)(a^2 (1 - e^2) - q^2) = (p.q)^2: a = 121.4 mas, and the ratio of the areas gives the tilt, cos i =
|p x q| / (a^2 sqrt(1 - e^2)), i = 44.3 degrees (the catalogue gives 134.2, the same tilt with the motion
retrograde on the sky).

Right: the declination of S2 against time, the VLT points of 2008 to 2016.5 (filled) and the 9 NTT points of 1992.2
to 2000.5 (hollow) moved later by the period. The shift that lays them best on the VLT track (linear between the VLT
points; least squares over 15.5 to 16.5 yr) is P = 16.04 yr. Then a = 0.1214 arcsec x 8300 = 1008 au at 8.3 kpc, and
M = 1008^3 / 16.04^2 = 4.0e6 solar masses: a is 3 % short of the 125.5 mas of the full fit, so M is about 10 % low.
The fit to all 145 points gives e = 0.835 and a = 114 mas, because the NTT points scatter by 5 to 11 mas.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_10c import D_AU, astrometry, sgra, sky_box

OBS = astrometry()
VLT = sorted((r["epoch_yr"], r["x_mas"], r["y_mas"]) for r in OBS if r["instrument"] == "VLT")
NTT = [(r["epoch_yr"], r["x_mas"], r["y_mas"]) for r in OBS if r["instrument"] == "NTT" and r["epoch_yr"] < 2000.6]
TV, XV, YV = (np.array(col) for col in zip(*VLT, strict=True))

# the conic, its centre, Q, e
_A, _B, _C, _D, _E = np.linalg.lstsq(np.stack([XV * XV, XV * YV, YV * YV, XV, YV], 1), np.ones(TV.size), rcond=None)[0]
MQ = np.array([[_A, _B / 2], [_B / 2, _C]])
C = np.linalg.solve(2 * MQ, -np.array([_D, _E]))
K = 1 + C @ MQ @ C                                   # (r - C)^T MQ (r - C) = K on the ellipse
S = math.sqrt(K / (C @ MQ @ C))
Q = C - S * C
E = 1 / S
P_ = Q - C
Q_ = np.array([-(MQ @ P_)[1], (MQ @ P_)[0]])        # along the tangent at Q
Q_ = Q_ * math.sqrt(K / (Q_ @ MQ @ Q_))
if Q_[0] < 0:                                        # q points east (left), clear of p
    Q_ = -Q_
PP, QQ, PQ = P_ @ P_, Q_ @ Q_, P_ @ Q_
A2 = max(np.roots([1 - E * E, -(QQ + (1 - E * E) * PP), PP * QQ - PQ * PQ]).real)
A_MAS = math.sqrt(A2)
INC = math.degrees(math.acos(abs(P_[0] * Q_[1] - P_[1] * Q_[0]) / (A2 * math.sqrt(1 - E * E))))

# the period: the shift that lays the NTT points of 1992-2000 on the VLT track
SHIFTS = np.linspace(15.5, 16.5, 10001)
COST = [sum((np.interp(t + s, TV, XV) - x) ** 2 + (np.interp(t + s, TV, YV) - y) ** 2 for t, x, y in NTT)
        for s in SHIFTS]
PER = float(SHIFTS[int(np.argmin(COST))])
A_AU = A_MAS / 1000 * D_AU
MASS = A_AU ** 3 / PER ** 2

assert TV.size == 133 and len(NTT) == 9
assert abs(np.hypot(*C) - 83.6) < 0.05 and abs(math.sqrt(PP) - 95.5) < 0.05 and abs(math.sqrt(QQ) - 55.6) < 0.05
assert abs(E - 0.875) < 0.001 and abs(A_MAS - 121.4) < 0.05 and abs(INC - 44.3) < 0.05, (E, A_MAS, INC)
assert abs(PER - 16.04) < 0.005 and abs(A_AU - 1008) < 1 and abs(MASS / 1e6 - 4.0) < 0.05, (PER, A_AU, MASS)
assert A_MAS >= math.sqrt(PP)

ALT = ("Two panels. Left: a map of the sky around Sgr A*, in thousandths of an arcsecond, north up and east to the "
       "left, with about 130 measured positions of S2 from 2002 to 2016 and the ellipse fitted to them, about 105 "
       "wide and 195 tall. A small cross marks its centre C, high in the ellipse. An arrow p runs from C straight "
       "down through Sgr A*, marked by an asterisk near the bottom, to the point Q where it meets the ellipse, the "
       "projected pericentre. A second arrow q runs from C to the left edge of the ellipse, and the rest of that "
       "chord is dashed; a short dashed line at Q, parallel to q, is the tangent there. Right: the declination of "
       "S2 against the year from 2008 to 2017; the filled points of 2008 to 2016 and the hollow points of 1992 to "
       "2000, moved 16.04 years later, lie on the same track.")


def ellipse_pts(n: int = 721) -> np.ndarray:
    phi = np.linspace(0, 2 * math.pi, n)
    return C + np.outer(np.cos(phi), P_) + np.outer(np.sin(phi), Q_)


@figure("a1-10-lab-s2", size=(FULL, 3.5), alt=ALT)
def lab_s2(c):
    T = sky_box(c, (0, 0, 130, 215), (50, -80), (-25, 190), [40, 0, -40, -80], [0, 50, 100, 150])
    c.label(T(-80, -25), r"\Delta\alpha\ (\mathrm{mas})", pos="above left", gap=2)
    c.label(T(50, 190), r"\Delta\delta\ (\mathrm{mas})", pos="below right", gap=2)
    for _, x, y in VLT:
        c.point(T(x, y), color="ink", r=0.8)
    el = ellipse_pts()
    c.curve(T(el[:, 0], el[:, 1]), color="accent")
    tc, tq = T(*C), T(*Q)
    # the conjugate diameter, the tangent at Q, the arrows p and q
    c.segment(T(*(C - Q_)), tc, color="ink", width=style.CTRL, dash="dashed")
    c.segment(T(*(Q - 0.45 * Q_)), T(*(Q + 0.45 * Q_)), color="muted", width=style.CTRL, dash="dashed")
    c.arrow(tc, tq, color="ink", width=style.VECTOR)
    c.arrow(tc, T(*(C + Q_)), color="ink", width=style.VECTOR)
    c.label(T(*(C + 0.42 * P_)), r"\mathbf{p}", pos="right", gap=2.5)
    c.label(T(*(C + 0.5 * Q_)), r"\mathbf{q}", pos="above", gap=2.5)
    for d in ((3, 3), (3, -3)):
        c.segment(tc - d, tc + d, color="ink", width=style.VECTOR)
    c.label(tc, "C", pos="above right", gap=3)
    c.point(tq, color="ink", r=1.8)
    c.label(tq, "Q", pos="below left", gap=2.5)
    sgra(c, T(0, 0), 7)
    c.text(T(0, 0) + (2, 2), "Sgr A*", pos="above right", gap=1)
    # the period
    X0 = 165.0
    F = sky_box(c, (X0, 0, X0 + 135, 215), (2007.5, 2017.0), (-25, 190), [2008, 2012, 2016], [0, 50, 100, 150])
    c.label(F(2017.0, -25), r"t\ (\mathrm{yr})", pos="above left", gap=2)
    keep = TV > 2007.5
    c.path(F(TV[keep], YV[keep]), color="muted", width=style.CONSTR)
    for t, y in zip(TV[keep], YV[keep], strict=True):
        c.point(F(t, y), color="ink", r=0.8)
    for t, _, y in NTT:
        c.point(F(t + PER, y), color="accent", hollow=True, r=2.0)
    for j, (name, kw) in enumerate((("VLT, 2008 to 2016", dict(color="ink", r=1.0)),
                                    ("NTT, 1992 to 2000, + 16.04 yr", dict(color="accent", hollow=True, r=2.0)))):
        p = F(2008.0, 30 - 16 * j)
        c.point(p, **kw)
        c.text(p, name, pos="right", gap=4)
