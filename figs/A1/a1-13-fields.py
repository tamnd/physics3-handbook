"""A1, Chapter 13, fig:exo-fields. The sky in galactic coordinates (Mollweide), with the field of Kepler and the 26
strips of the first two years of TESS as planned.

The strips (tess_sectors of _a1_13.py, after ricker2015): 13 in each half of the ecliptic sky, one every 360/13 deg
of ecliptic longitude; each is 24 deg wide and runs from 6 deg of ecliptic latitude over the pole to 12 deg beyond
it. Each cell of a grid of 240 x 120 on the Mollweide plane is shaded by the number of strips that hold its centre
(1, 2, 3 to 5, 6 to 13), cells in none are left white. The frames are turned by the obliquity 23.4393 deg and the
galactic matrix of the Hipparcos catalogue. Kepler's field: a square of sqrt(115) = 10.7 deg on a side, centred at
RA 19h 22m 40s, Dec +44.5 deg (borucki2010), drawn as an outline; the real field is a set of 42 detectors in a
rough square. The dashed line is the ecliptic.

Numbers checked below: the strips hold the ecliptic poles 13 times each; 80 to 95 percent of the sky lies in at
least one strip (the caption: most of the sky); the centre of Kepler's field lies at galactic latitude 13 to 14 deg
and in 1 to 3 strips.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style, tint

import _a1_12 as m
import _a1_13 as s

GAL_TO_ECL = s.ECL_TO_EQ.T @ s.EQ_TO_GAL.T                 # galactic vector to ecliptic vector
assert s.tess_count(np.array([0.0, 0.0, 1.0])) == 13 and s.tess_count(np.array([0.0, 0.0, -1.0])) == 13
J, I = np.mgrid[0:m.GH, 0:m.GW]
LL, BB = m.cell_lb(J, I)
XC = ((I + 0.5) / (m.GW / 2) - 1) * 2 * math.sqrt(2)
YC = (1 - (J + 0.5) / (m.GH / 2)) * math.sqrt(2)
INSIDE = (XC / (2 * math.sqrt(2))) ** 2 + (YC / math.sqrt(2)) ** 2 <= 1
CNT = s.tess_count(s.unit(LL, BB) @ GAL_TO_ECL.T)
LEVEL = np.select([CNT == 0, CNT == 1, CNT == 2, CNT <= 5], [0, 1, 2, 3], 4)
LEVEL = np.where(INSIDE, LEVEL, -1)
# the share of the sky in at least one strip, by a fine grid weighted by area
_lo, _la = np.meshgrid(np.arange(0.25, 360, 0.5), np.arange(-89.75, 90, 0.5))
_c = s.tess_count(s.unit(_lo, _la))
SKY = float(np.sum((_c > 0) * np.cos(np.radians(_la))) / np.sum(np.cos(np.radians(_la))))
assert 0.80 < SKY < 0.95, SKY
FILLS = ["white", tint("accent", 0.15), tint("accent", 0.32), tint("accent", 0.52), tint("accent", 0.8)]
W = 6.0
STEP = W / m.GW
SC = W / (4 * math.sqrt(2))


def eq_to_gal(ra, dec):
    return s.lonlat(s.unit(ra, dec) @ s.EQ_TO_GAL.T)


_kl, _kb = eq_to_gal(s.KEPLER_RA, s.KEPLER_DEC)
assert 13 < _kb < 14, _kb
assert 1 <= s.tess_count(s.unit(s.KEPLER_RA, s.KEPLER_DEC) @ s.ECL_TO_EQ) <= 3


def kepler_outline() -> np.ndarray:
    h = s.KEPLER_SIDE / 2
    e = np.linspace(-h, h, 21)
    sq = np.concatenate([np.stack([e, -h + 0 * e], 1), np.stack([h + 0 * e, e], 1), np.stack([e[::-1], h + 0 * e], 1),
                         np.stack([-h + 0 * e, e[::-1]], 1)])
    dec = s.KEPLER_DEC + sq[:, 1]
    ra = s.KEPLER_RA + sq[:, 0] / np.cos(np.radians(dec))
    lg, bg = eq_to_gal(ra, dec)
    x, y = m.mollweide(lg, bg)
    return np.stack([SC * x, SC * y], 1)


def ecliptic() -> list[np.ndarray]:
    lam = np.arange(0, 360.01, 1.0)
    v = s.unit(lam, 0 * lam) @ s.ECL_TO_EQ.T @ s.EQ_TO_GAL.T
    lg, bg = s.lonlat(v)
    x, y = m.mollweide(lg, bg)
    pts = np.stack([SC * x, SC * y], 1)
    cut = np.nonzero(np.abs(np.diff(pts[:, 0])) > 1.0)[0] + 1
    return [p for p in np.split(pts, cut) if len(p) > 1]


ALT = ("A map of the whole sky in an oval, in galactic coordinates, with the Milky Way along the middle. Shaded "
       "bands, the strips that TESS was planned to watch, cover most of the oval. They overlap more and more toward "
       "two points above and below the dashed line of the ecliptic, the poles of the ecliptic, where the shade is "
       "darkest: 6 to 13 strips. A thin unshaded belt runs along the ecliptic. A small square outline above the "
       "middle line, left of centre, marks the field of Kepler in Cygnus and Lyra. A key on the right gives the "
       "shades for 1, 2, 3 to 5 and 6 to 13 strips.")


@figure("a1-13-fields", size=(FULL, 2.5), alt=ALT)
def fields(c):
    m.draw_cells(c, LEVEL, FILLS, -W / 2, W / 4, STEP, skip=0)
    m.mask_outside(c, 0.0, SC, 2.5 * STEP)
    c.path([tuple(SC * p) for p in m.ellipse()], color="ink", width=style.AXIS, closed=True)
    for seg in ecliptic():
        c.path(seg, color="ink", width=style.CONSTR, dash="dashed")
    k = kepler_outline()
    c.path(k, color="ink", width=style.VECTOR, closed=True)
    kx, ky = float(np.mean(k[:, 0])), float(np.max(k[:, 1]))
    c.text((kx, ky), "Kepler", pos="above", size="footnotesize")
    x0, y0, h = 3.45, 0.85, 0.26
    c.text((x0, y0 + 0.42), "TESS strips", pos="right", size="footnotesize")
    for n, lab in enumerate(["1", "2", "3 to 5", "6 to 13"]):
        y = y0 - n * (h + 0.12)
        c.polygon([(x0, y), (x0 + 0.4, y), (x0 + 0.4, y + h), (x0, y + h)], fill=FILLS[n + 1], color="ink",
                  width=style.AXIS)
        c.text((x0 + 0.5, y + h / 2), lab, pos="right", size="footnotesize")
    c.text((x0, -1.05), "dashed: ecliptic", pos="right", size="footnotesize")
