"""A1, Chapter 10, fig:mwy-exr-s38 (exr:mwy-s38). The orbit of the star S38 on the sky, with its elements, for the
problem that weighs Sgr A* with a second star.

The ellipse is the orbit of the elements of S38 in Table 3 of gillessen2017 (data/A1/gravity-s2): a = 0.1416 arcsec,
e = 0.820, i = 171.1 degrees, Omega = 101.1 degrees, omega = 18.0 degrees, pericentre 2003.19, P = 19.2 yr, put on
the sky as in fig:mwy-s2-orbit (_a1_10c.py), north up and east to the left. The tilt is 9 degrees from face-on, so
the ellipse on the sky is nearly the true one: Sgr A* sits almost at its focus. The dots are the places of the star
at the start of each second year from 2004; the pericentre is marked with its date. The bar is 0.05 arcsec, 415 au
at 8.3 kpc.

The answer of the problem: a = 0.1416 x 8300 = 1175 au and M = 1175^3 / 19.2^2 = 4.4 million solar masses, as S2
gives (4.4 at the same distance). The program checks these numbers, and that Sgr A* lies within 1 mas of the focus
of the ellipse on the sky.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

from _a1_10c import D_AU, elements, ellipse, sgra, sky, sky_box, sky_E, stars

ROW = stars()["S38"]
EL = elements(ROW)
ORB = ellipse(EL) / 1000.0                                  # arcsec
A_AU = ROW["a_arcsec"] * D_AU
MASS = A_AU ** 3 / ROW["P_yr"] ** 2
YEARS = np.arange(2004.0, 2022.1, 2.0)
assert abs(ROW["a_arcsec"] - 0.1416) < 1e-6 and abs(ROW["e"] - 0.8201) < 1e-6 and abs(ROW["P_yr"] - 19.2) < 1e-6
assert abs(A_AU - 1175) < 1 and abs(MASS / 1e6 - 4.40) < 0.01, (A_AU, MASS)
# the focus of the sky ellipse: the centre plus the half of the long axis times e', from the shape on the sky
_c = 0.5 * (sky_E(EL, 0.0) + sky_E(EL, math.pi))            # the centre (the images of peri and apo straddle it)
_d = np.hypot(*(ORB * 1000 - _c).T)
_ap, _bp = _d.max(), _d.min()
_far = (ORB * 1000)[np.argmax(_d)] - _c
FOCUS = [_c + s * math.sqrt(_ap ** 2 - _bp ** 2) * _far / _ap for s in (1, -1)]
assert min(np.hypot(*f) for f in FOCUS) < 1.0

ALT = ("A map of the sky around Sgr A*, north up and east to the left, in arcseconds. The orbit of the star S38 is an "
       "ellipse about 0.28 arcseconds wide and 0.16 tall, lying across the picture, with Sgr A*, marked by an "
       "asterisk, close to its left end. Dots mark the star every two years from 2004 to 2022, close together far "
       "from Sgr A* and far apart near it; the pericentre is marked 2003.2. Beside the map are the elements: a "
       "equal to 0.1416 arcseconds, e equal to 0.820, P equal to 19.2 years, i equal to 171 degrees, at a distance "
       "of 8.3 kiloparsecs.")


@figure("a1-10-exr-s38", size=(WIDE, 2.2), alt=ALT)
def exr_s38(c):
    K = 600.0
    T = sky_box(c, (0, 0, 0.44 * K, 0.22 * K), (0.16, -0.28), (-0.12, 0.10), [0.1, 0.05, 0, -0.05, -0.1, -0.15,
                -0.2, -0.25], [-0.1, -0.05, 0, 0.05, 0.1])
    c.label(T(-0.28, -0.12), r"\Delta\alpha\ ('')", pos="above left", gap=2)
    c.label(T(0.16, 0.10), r"\Delta\delta\ ('')", pos="below right", gap=2)
    c.curve(T(ORB[:, 0], ORB[:, 1]), color="accent")
    sgra(c, T(0, 0), 7)
    c.text(T(0, 0) + (2, -2), "Sgr A*", pos="below right", gap=1)
    for t in YEARS:
        c.point(T(*(sky(EL, t) / 1000.0)), color="ink", r=1.3)
    for t, pos in ((2004.0, "above left"), (2010.0, "left"), (2016.0, "left")):
        c.text(T(*(sky(EL, t) / 1000.0)), f"{t:.0f}", pos=pos, gap=3)
    pp = T(*(sky_E(EL, 0.0) / 1000.0))
    c.point(pp, color="accent", hollow=True, r=2.6)
    c.text(pp, "pericentre", pos="above left", gap=2, color="accent")
    c.text(pp, "2003.2", pos="below left", gap=2, color="accent")
    b = T(-0.08, -0.065)
    c.segment(b, b + (0.05 * K, 0), color="ink", width=style.CURVE)
    c.label(b + (0.025 * K, 0), r"0.05'' = 415\ \mathrm{au}", pos="above", gap=2)
    x, y = 0.44 * K + 14, 0.19 * K
    for j, s in enumerate((r"a = 0.1416''", r"e = 0.820", r"P = 19.2\ \mathrm{yr}", r"i = 171^\circ",
                           r"R_0 = 8.3\ \mathrm{kpc}")):
        c.label((x, y - 15 * j), s, pos="right", gap=0)
