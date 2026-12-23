"""A1, Chapter 10, fig:mwy-s-stars. The orbits of the S-stars on the sky, all around the one focus, Sgr A*.

The orbits are the ellipses of the elements of Table 3 of gillessen2017 (data/A1/gravity-s2), put on the sky as in
fig:mwy-s2-orbit (_a1_10c.py): north up, east (larger right ascension) to the left. Left: ten stars within about
half an arcsecond, S2, S4, S9, S12, S13, S14, S18, S21, S38 and S55, with the name of each beside its orbit.
Right: the box of the left drawn 2.5 times larger, with the three stars of the shortest periods, S2 (16.0 yr), S38
(19.2 yr) and S55 (12.8 yr). S2 is in the accent. At 8.3 kpc 1 arcsec is 8300 au.

The program checks the one mass: a^3 / P^2 with a in au (a in arcsec times 8300) gives the same mass for the ten
stars to 2 %, between 4.34 and 4.43 million solar masses. (The periods of Table 3 come from one fit of all the stars
round one mass, so this is a check of the reading of the table, not an independent weighing.) The moving figure
mwy-s2 sets these orbits going.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_10c import D_AU, elements, ellipse, sgra, sky_box, stars

S = stars()
LEFT = ["S4", "S9", "S12", "S13", "S14", "S18", "S21", "S38", "S55", "S2"]
NEAR = ["S38", "S55", "S2"]
EL = {n: elements(S[n]) for n in LEFT}
MASS = {n: (S[n]["a_arcsec"] * D_AU) ** 3 / S[n]["P_yr"] ** 2 for n in LEFT}
assert max(MASS.values()) / min(MASS.values()) < 1.02, MASS
assert 4.33e6 < min(MASS.values()) and max(MASS.values()) < 4.44e6, MASS
ORB = {n: ellipse(EL[n]) / 1000.0 for n in LEFT}           # arcsec
assert all(np.abs(ORB[n][:, 0]).max() < 0.41 and np.abs(ORB[n][:, 1]).max() < 0.52 for n in LEFT)
BOX = (0.11, -0.28, -0.20, 0.20)                            # the zoom: RA from 0.11 to -0.28, Dec from -0.20 to 0.20
assert all(BOX[1] < ORB[n][:, 0].min() and ORB[n][:, 0].max() < BOX[0] and BOX[2] < ORB[n][:, 1].min()
           and ORB[n][:, 1].max() < BOX[3] for n in NEAR)

ALT = ("Two maps of the sky around Sgr A*, north up and east to the left. Left: the orbits of ten stars, about one "
       "arcsecond across in all, drawn as ellipses of many shapes and tilts, some nearly circles, some long and thin, "
       "seen from the side as almost straight lines. Every one has Sgr A*, marked by an asterisk, at a focus. A box "
       "round the centre is drawn larger on the right, with the three smallest orbits: S2, a long ellipse about 0.2 "
       "arcseconds tall, in red; S38, which runs west to about 0.26 arcseconds; and S55, the smallest, with a period "
       "of 12.8 years.")

AWAY = {"S4": 180, "S9": -90, "S12": 90, "S13": 225, "S14": 135, "S18": -45, "S21": 0, "S38": -60, "S55": -45,
        "S2": 30}            # the direction on the page of the label of each orbit, from its outermost point that way


def tip(n: str) -> np.ndarray:
    """The point of the orbit of n farthest toward its label (east is left on the page)."""
    a = math.radians(AWAY[n])
    o = ORB[n]
    return o[np.argmax(-o[:, 0] * math.cos(a) + o[:, 1] * math.sin(a))]


def orbit(c, T, n: str, width: float):
    o = ORB[n]
    c.curve(T(o[:, 0], o[:, 1]), color="accent" if n == "S2" else "ink", width=width)


@figure("a1-10-s-stars", size=(FULL, 3.0), alt=ALT)
def s_stars(c):
    K = 250.0                                                # drawing units per arcsec on the left
    T = sky_box(c, (0, 0, 0.83 * K, 1.12 * K), (0.43, -0.40), (-0.52, 0.60), [0.4, 0.2, 0, -0.2, -0.4],
                [-0.4, -0.2, 0, 0.2, 0.4])
    c.label(T(-0.40, -0.52), r"\Delta\alpha\ ('')", pos="above left", gap=2)
    c.label(T(0.43, 0.60), r"\Delta\delta\ ('')", pos="below right", gap=2)
    for n in LEFT:
        orbit(c, T, n, style.CTRL if n != "S2" else style.VECTOR)
        if n not in NEAR:
            c.text(T(*tip(n)), n, pos=60 if n == "S14" else AWAY[n], gap=2.5)
    sgra(c, T(0, 0), 5)
    b0, b1 = T(BOX[0], BOX[2]), T(BOX[1], BOX[3])
    c.path([b0, (b1[0], b0[1]), b1, (b0[0], b1[1])], color="muted", width=style.CONSTR, closed=True)
    # the zoom
    k = 2.5
    X0 = 0.83 * K + 45
    w, h = k * K * (BOX[0] - BOX[1]), k * K * (BOX[3] - BOX[2])
    Y0 = 0.56 * K - h / 2
    Z = sky_box(c, (X0, Y0, X0 + w, Y0 + h), (BOX[0], BOX[1]), (BOX[2], BOX[3]), [0.1, 0, -0.1, -0.2],
                [-0.2, -0.1, 0, 0.1, 0.2])
    c.path([b1, (X0, Y0 + h)], color="muted", width=style.CONSTR)
    c.path([(b1[0], b0[1]), (X0, Y0)], color="muted", width=style.CONSTR)
    for n in NEAR:
        orbit(c, Z, n, style.CURVE if n == "S2" else style.VECTOR)
        c.text(Z(*tip(n)), n, pos=AWAY[n], gap=3, color="accent" if n == "S2" else "ink")
    sgra(c, Z(0, 0), 8)
    c.segment(Z(0.004, 0.006), Z(0.06, 0.11), color="ink", width=style.CONSTR)
    c.text(Z(0.06, 0.11), "Sgr A*", pos="above", gap=1.5)
