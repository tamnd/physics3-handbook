"""A1, Chapter 10, fig:mwy-s2-orbit. The orbit of the star S2 around Sgr A* on the sky: the measured positions and
the Kepler ellipse of its elements.

The points are the 145 positions of S2 relative to Sgr A* of gillessen2017 (Table 5, data/A1/gravity-s2), from 1992.2
to 2016.5: 11 with the NTT (SHARP, hollow), 133 with the VLT (NACO, filled) and one with Gemini (grey). The offset in
right ascension grows to the left (east), as on a picture of the sky with north up. The ellipse is the orbit of the
elements of S2 in Table 3 of the same paper (a = 0.1255 arcsec, e = 0.884, i = 134.2 degrees, Omega = 226.9 degrees,
omega = 65.5 degrees, pericentre 2002.33, P = 16.00 yr), put on the sky by the Thiele-Innes constants (_a1_10c.py).
Sgr A* is at a focus of the true orbit, not of the ellipse on the sky, which is the true one seen at a slant. The
pericentre on the sky is the point of the ellipse at E = 0; S2 passed it in 2002.33 and, 16.00 yr later, in 2018.33
(GRAVITY timed it on 19 May 2018, 2018.38, gravity2018). The box on the right is the region of the pericentre drawn
2.4 times larger, where the error bars of 2 to 5 mas of 2002 show. The bar is 50 mas, 415 au at 8.3 kpc.

The program checks that the ellipse passes the data: the median distance of a point from the ellipse is 0.35 mas,
every VLT point is within 2.0 mas of it, every point within 8 mas (the NTT ones of the 1990s are the farthest) and
within 3.5 times its error. On the sky the pericentre lies 11.0 mas from Sgr A* (the true distance, a (1 - e) =
14.6 mas, is foreshortened).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_10c import D_AU, astrometry, dist_to_curve, elements, ellipse, sgra, sky, sky_E, sky_box, stars

S2 = elements(stars()["S2"])
OBS = astrometry()
XY = np.array([(r["x_mas"], r["y_mas"]) for r in OBS])
ERR = np.array([(r["e_x_mas"], r["e_y_mas"]) for r in OBS])
INST = [r["instrument"] for r in OBS]
CURVE = ellipse(S2, 20001)
DIST = dist_to_curve(XY, CURVE)
VLT = np.array([k == "VLT" for k in INST])
SIG = np.hypot(*ERR.T) / math.sqrt(2)
PERI = sky_E(S2, 0.0)
assert len(OBS) == 145 and sum(VLT) == 133 and INST.count("NTT") == 11
assert np.median(DIST) < 0.5 and DIST[VLT].max() < 2.5 and DIST.max() < 8.5 and (DIST / SIG).max() < 4
assert abs(S2[6] - 16.0) < 0.01 and abs(S2[5] + S2[6] - 2018.33) < 0.005
assert abs(np.hypot(*PERI) - 11.0) < 0.1 and abs(0.05 * D_AU - 415) < 1

ALT = ("A map of the sky around Sgr A*, in thousandths of an arcsecond, with north up and east to the left. About 145 "
       "measured positions of the star S2, from 1992 to 2016, lie on a long thin ellipse about 105 wide and 195 tall. "
       "Sgr A*, marked by a small asterisk, sits near the bottom of the ellipse, close to one end, not at its "
       "centre. The pericentre, where S2 passes closest to Sgr A*, is marked; S2 passed it in 2002 and again in "
       "2018. On the right the region of the pericentre is drawn larger, with the error bars of the points of "
       "2002, a few thousandths of an arcsecond, and the ellipse running through them. A bar marks 50 thousandths "
       "of an arcsecond, 415 astronomical units.")

ZX, ZY, ZK = (40.0, -15.0), (-20.0, 30.0), 2.4    # the RA and Dec range of the zoom, and its scale


def points(c, T, k: float, bars: bool):
    """The positions, mapped by T; with bars, their error bars, k drawing units per mas."""
    for (x, y), (ex, ey), inst in zip(XY, ERR, INST, strict=True):
        p = T(x, y)
        if bars:
            c.segment(p - (k * ex, 0), p + (k * ex, 0), color="ink", width=style.CONSTR)
            c.segment(p - (0, k * ey), p + (0, k * ey), color="ink", width=style.CONSTR)
        if inst == "NTT":
            c.point(p, color="ink", hollow=True, r=1.5)
        elif inst == "GEMINI":
            c.point(p, color="muted", r=1.5)
        else:
            c.point(p, color="ink", r=0.9)


@figure("a1-10-s2-orbit", size=(FULL, 3.4), alt=ALT)
def s2_orbit(c):
    # the whole orbit: RA from +50 (left) to -80 (right), Dec from -25 to 190, 1 unit per mas
    T = sky_box(c, (0, 0, 130, 215), (50, -80), (-25, 190), [40, 0, -40, -80], [0, 50, 100, 150])
    DRAW = ellipse(S2, 1441)
    c.curve(T(DRAW[:, 0], DRAW[:, 1]), color="accent")
    points(c, T, 1.0, False)
    sgra(c, T(0, 0), 7)
    c.text(T(0, 0) + (3, -2), "Sgr A*", pos="below right", gap=1)
    c.label(T(-80, -25), r"\Delta\alpha\ (\mathrm{mas})", pos="above left", gap=2)
    c.label(T(50, 190), r"\Delta\delta\ (\mathrm{mas})", pos="below right", gap=2)
    # the directions on the sky and the bar
    o = T(-30, 115)
    c.arrow(o, o + (0, 18), color="ink", width=style.CTRL)
    c.arrow(o, o - (18, 0), color="ink", width=style.CTRL)
    c.text(o + (0, 18), "N", pos="above", gap=1)
    c.text(o - (18, 0), "E", pos="left", gap=1)
    b = T(30, 60)
    c.segment(b, b + (50, 0), color="ink", width=style.CURVE)
    c.text(b + (25, 0), "50 mas = 415 au", pos="above", gap=2)
    # the motion: an arrow along the ellipse in 2006 to 2007
    q0, q1 = sky(S2, 2006.6), sky(S2, 2007.6)
    c.arrow(T(*q0) + (10, 0), T(*q1) + (10, 0), color="accent", width=style.VECTOR)
    # the box of the zoom
    z0, z1 = T(ZX[0], ZY[0]), T(ZX[1], ZY[1])
    c.path([z0, (z1[0], z0[1]), z1, (z0[0], z1[1])], color="muted", width=style.CONSTR, closed=True)
    # the zoom, to the right
    X0 = 170.0
    w, h = ZK * (ZX[0] - ZX[1]), ZK * (ZY[1] - ZY[0])
    Z = sky_box(c, (X0, 215 - h, X0 + w, 215), ZX, ZY, [40, 20, 0], [-20, 0, 20])
    c.path([(z1[0], z1[1]), (X0, 215)], color="muted", width=style.CONSTR)
    c.path([(z1[0], z0[1]), (X0, 215 - h)], color="muted", width=style.CONSTR)


    keep = (XY[:, 0] < ZX[0]) & (XY[:, 0] > ZX[1]) & (XY[:, 1] < ZY[1]) & (XY[:, 1] > ZY[0])
    arc = sky_E(S2, np.linspace(-math.pi, math.pi, 4001))
    seg = [p for p in arc if ZX[1] < p[0] < ZX[0] and ZY[0] < p[1] < ZY[1]]

    c.curve(Z(np.array(seg)[:, 0], np.array(seg)[:, 1]), color="accent")
    for (x, y), (ex, ey), inst, k in zip(XY, ERR, INST, keep, strict=True):
        if not k:
            continue
        p = Z(x, y)
        c.segment(p - (ZK * ex, 0), p + (ZK * ex, 0), color="ink", width=style.CONSTR)
        c.segment(p - (0, ZK * ey), p + (0, ZK * ey), color="ink", width=style.CONSTR)
        c.point(p, color="ink", hollow=inst == "NTT", r=1.5 if inst == "NTT" else 1.1)
    sgra(c, Z(0, 0), 10)
    c.text(Z(0, 0) + (4, -3), "Sgr A*", pos="below right", gap=1)
    pp = Z(*PERI)
    c.point(pp, color="accent", hollow=True, r=3.2)
    c.text(pp, "pericentre: 2002.3 and 2018.3", pos="below left", gap=4, color="accent")
    # the legend, under the zoom
    y = 215 - h - 40
    for j, (name, kw) in enumerate((("VLT", dict(color="ink", r=1.1)), ("NTT", dict(color="ink", hollow=True, r=1.5)),
                                    ("Gemini", dict(color="muted", r=1.5)))):
        p = (X0 + 6, y - 14 * j)
        c.point(p, **kw)
        c.text(p, name, pos="right", gap=4)
    c.path([(X0 + 62, y), (X0 + 78, y)], color="accent", width=style.CURVE)
    c.text((X0 + 78, y), "Kepler orbit", pos="right", gap=3, color="accent")
