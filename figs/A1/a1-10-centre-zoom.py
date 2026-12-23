"""A1, Chapter 10, fig:mwy-centre-zoom. Four views of the centre of the Galaxy, each a zoom into the middle of the one
before: the Galaxy, the central parsec, the cluster of the S-stars, and the orbit of S2.

The first panel is a sketch: a disk 30 kpc across with four spiral arms (logarithmic spirals of pitch 12 degrees, not
a map), the Sun 8.2 kpc from the centre (R0 of _a1_10.py). The second is the central parsec, 1.2 pc across, with
stars thrown at random (a fixed seed) with the surface density of the nuclear star cluster, falling as R^-0.8 (a
density r^-1.8 in space); it is a picture of the crowding, not of real stars. The last two are drawn from the elements
of Table 3 of gillessen2017 (data/A1/gravity-s2, as fig:mwy-s-stars): the third, 1.2 arcsec across, holds the orbits
of the ten stars of fig:mwy-s-stars, and the fourth, 0.24 arcsec across, the orbit of S2 with Sgr A* at its focus.
At the distance 8.3 kpc of the sums of the chapter, 1 pc is 24.9 arcsec and 1 arcsec is 0.0402 pc = 8300 au.
North is up and east to the left in the last three. Each small square marks the field of the next panel; in the
first panel it is drawn larger than the true field (1.2 pc is 0.004 of the width), so it is only a mark.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _a1_10 import R0
from _a1_10c import D_AU, D_PC, elements, ellipse, sgra, stars

AS_PER_PC = 206264.806 / D_PC              # arcsec per pc at 8.3 kpc
PC_PER_AS = 1 / AS_PER_PC
assert abs(AS_PER_PC - 24.85) < 0.01 and abs(PC_PER_AS - 0.0402) < 0.0001 and abs(R0 - 8.2) < 1e-9

S = 100.0                                  # the side of a panel
GAP = 26.0
X = [k * (S + GAP) for k in range(4)]      # the left side of each panel
# the field of each panel across: 30 kpc (and a margin), 1.2 pc, 1.2 arcsec, 0.24 arcsec
FIELD2_PC, FIELD3_AS, FIELD4_AS = 1.2, 1.2, 0.24
K1 = S / 34.0                              # units per kpc
K2 = S / FIELD2_PC                         # units per pc
K3 = S / FIELD3_AS                         # units per arcsec
K4 = S / FIELD4_AS
# the field of panel 3 in pc, as a square of panel 2
SQ2 = FIELD3_AS * PC_PER_AS * K2
assert abs(FIELD3_AS * PC_PER_AS - 0.048) < 0.001 and abs(SQ2 - 4.0) < 0.05

ST = stars()
NAMES = ["S4", "S9", "S12", "S13", "S14", "S18", "S21", "S38", "S55", "S2"]
ORB = {n: ellipse(elements(ST[n]), 721) / 1000.0 for n in NAMES}      # arcsec, (RA, Dec)
assert all(np.abs(ORB[n]).max() < 0.5 * FIELD3_AS for n in NAMES)
S2O = ORB["S2"]
C4 = np.array([(S2O[:, 0].max() + S2O[:, 0].min()) / 2, (S2O[:, 1].max() + S2O[:, 1].min()) / 2])
assert np.all(np.abs(S2O - C4) < 0.5 * FIELD4_AS)
assert abs(S2O[:, 1].max() - S2O[:, 1].min() - 0.193) < 0.001              # S2 is 0.19 arcsec tall on the sky
assert abs(0.12 * D_AU - 996) < 1                                       # the bar of panel 4: 0.12'' is 1000 au

ALT = ("Four square panels in a row, each a zoom into the middle of the one before. First, a sketch of the Galaxy "
       "seen from above, a disk with spiral arms, the Sun marked 8.2 kiloparsecs from the centre, with a bar of 10 "
       "kpc. Second, the central parsec: a crowd of stars, densest in the middle, round Sgr A*, with a bar of half a "
       "parsec, about 12 arcseconds. Third, the S-stars: ten orbits of many shapes round Sgr A*, about one "
       "arcsecond across, with a bar of 0.5 arcseconds, 0.02 parsecs. Fourth, the orbit of S2 by itself, a long ellipse "
       "0.2 arcseconds tall with Sgr A* near its lower end, with a bar of 1000 au, 0.12 arcseconds.")


def frame(c, k: int):
    x = X[k]
    c.path([(x, 0), (x + S, 0), (x + S, S), (x, S)], color="ink", width=0.5, closed=True)


def bar(c, k: int, length: float, words: str):
    p = np.array([X[k] + S / 2 - length / 2, -6.0])
    c.segment(p, p + (length, 0), color="ink", width=style.CURVE)
    c.text(p + (length / 2, 0), words, pos="below", gap=2, size="footnotesize")


def square(c, k: int, side: float):
    """The field of panel k + 1 as a square in the middle of panel k, with the lines to the next panel."""
    cx, cy = X[k] + S / 2, S / 2
    h = side / 2
    c.path([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)], color="accent",
           width=style.CTRL, closed=True)
    for y0, y1 in ((cy + h, S), (cy - h, 0)):
        c.segment((cx + h, y0), (X[k + 1], y1), color="muted", width=style.CONSTR)


@figure("a1-10-centre-zoom", size=(FULL, 1.55), aspect="equal", alt=ALT)
def centre_zoom(c):
    for k in range(4):
        frame(c, k)
    # 1: the Galaxy, a sketch
    g = np.array([X[0] + S / 2, S / 2])
    th = np.linspace(0, 2 * math.pi, 181)
    c.path([g + 15 * K1 * np.array([math.cos(t), math.sin(t)]) for t in th], color=None, closed=True,
           fill=tint("ink", 0.9))
    c.path([g + 6 * K1 * np.array([math.cos(t), math.sin(t)]) for t in th], color=None, closed=True,
           fill=tint("ink", 0.78))
    pitch = math.radians(12)
    for j in range(4):
        r = np.linspace(3.0, 15.0, 120)
        phi = j * math.pi / 2 + np.log(r / 3.0) / math.tan(pitch)
        c.path([g + K1 * ri * np.array([math.cos(p), math.sin(p)]) for ri, p in zip(r, phi)], color=tint("ink", 0.45),
               width=style.CTRL)
    c.circle(g, 2.0 * K1, fill=tint("ink", 0.6), color=None)
    sun = g + (0, -R0 * K1)
    c.point(sun, r=1.8, color="accent")
    c.text(sun, "Sun", pos="below", gap=2.5, size="footnotesize", halo=True)
    bar(c, 0, 10 * K1, "10 kpc")
    square(c, 0, 4.0)
    # 2: the central parsec, a picture of the crowding
    rng = np.random.default_rng(10)
    n = 900
    rr = (rng.random(n) ** (1 / 1.2)) * 0.85         # surface density ~ R^-0.8 out to 0.85 pc
    aa = rng.random(n) * 2 * math.pi
    q = np.array([X[1] + S / 2, S / 2])
    for ri, ai in zip(rr, aa):
        p = q + K2 * ri * np.array([math.cos(ai), math.sin(ai)])
        if X[1] + 1.5 < p[0] < X[1] + S - 1.5 and 1.5 < p[1] < S - 1.5 and np.hypot(*(p - q)) > SQ2:
            c.point(p, r=0.45, color="muted")
    bar(c, 1, 0.5 * K2, "0.5 pc = $12''$")
    square(c, 1, SQ2)
    # 3: the S-stars
    o3 = np.array([X[2] + S / 2, S / 2])
    for nme in NAMES:
        if nme != "S2":
            c.path(o3 + K3 * ORB[nme] * (-1, 1), color="ink", width=style.CONSTR)
    c.path(o3 + K3 * ORB["S2"] * (-1, 1), color="accent", width=style.CTRL)
    sgra(c, o3, 4.0)
    bar(c, 2, 0.5 * K3, "$0.5''$ = 0.02 pc")
    # the field of panel 4, centred on the orbit of S2
    c4 = o3 + K3 * C4 * (-1, 1) + (15 * K3 / K4, 0)          # as panel 4, whose orbit sits 15 units left
    h = FIELD4_AS * K3 / 2
    c.path([c4 + (-h, -h), c4 + (h, -h), c4 + (h, h), c4 + (-h, h)], color="accent", width=style.CTRL, closed=True)
    c.segment(c4 + (h, h), (X[3], S), color="muted", width=style.CONSTR)
    c.segment(c4 + (h, -h), (X[3], 0), color="muted", width=style.CONSTR)
    # 4: the orbit of S2
    o4 = np.array([X[3] + S / 2 - 15, S / 2]) - K4 * C4 * (-1, 1)          # the orbit a little left of the middle
    c.curve(o4 + K4 * S2O * (-1, 1), color="accent", width=style.CURVE)
    sgra(c, o4, 6.0)
    near = S2O[np.abs(S2O[:, 1]) < 0.012]
    xr = o4[0] + K4 * (-near[:, 0]).max() + 3                  # just right of the orbit, level with Sgr A*
    c.segment(o4 + (3, 0), (xr, o4[1]), color="muted", width=style.CONSTR)
    c.text((xr, o4[1]), "Sgr A*", pos="right", gap=1, size="footnotesize")
    bar(c, 3, 0.12 * K4, "1000 au = $0.12''$")
    for k, words in enumerate(("the Galaxy", "the central parsec", "the S-stars", "the orbit of S2")):
        c.text((X[k] + S / 2, S), words, pos="above", gap=3)
