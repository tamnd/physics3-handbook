"""A1, Chapter 6, fig:dst-barnard. Barnard's star over 20 years against the far stars: its place every 5 years from
2006 to 2026 in a field 6 arcmin square, north up and east to the left, with the other stars of the field at 2016.

The stars are the sources of Gaia DR3 with G < 18 in the box around Barnard's star (data/A1/gaia-dr3-hyades,
barnard-field.csv), each a dot whose area grows with its brightness. The places of Barnard's star come from its DR3
position at 2016.0 and its proper motion, -801.6 mas/yr in right ascension (times cos dec) and 10362.4 mas/yr in
declination, along a straight line. The yearly wiggle of its parallax, 0.55 arcsec, is too small to see at this
scale, and so are the motions of the other stars, a few mas a year. The program checks that the star moves 208 arcsec in
20 years.
"""

import math

import _a1_06 as k
from phb.figlib import HALF, figure

B = k.gaia_named()["Barnard's star"]
RA0, DE0 = B["ra"], B["dec"]
MU = k.pm_total(B)
assert round(MU / 1000 * 20) == 208 and round(B["parallax"] / 1000, 2) == 0.55
YEARS = (2006, 2011, 2016, 2021, 2026)
FIELD = k.barnard_field()
assert len(FIELD) == 117


def xy(ra: float, dec: float) -> tuple[float, float]:
    """The place in arcmin about the star at 2016.0, east to the left."""
    x, y = k.tangent(ra, dec, RA0, DE0)
    return 60 * x, 60 * y


def r_dot(g: float) -> float:
    return max(0.45, min(2.6, 0.45 + 0.3 * (17.5 - g)))


ALT = ("A square patch of sky 6 arcminutes on a side, north up and east to the left, with about a hundred faint "
       "stars as black dots of different sizes, scattered at random. Five red dots in a nearly vertical line, about "
       "0.9 arcminutes apart, mark Barnard's star in 2006, 2011, 2016, 2021 and 2026, moving up the field, a little "
       "to the right. Over the 20 years it moves about 3.5 arcminutes, while the other stars stay in place.")


@figure("a1-06-barnard", size=(HALF, 2.6), alt=ALT)
def barnard(c):
    h = 3.0
    c.view(-h, h, -h, h)
    c.path([(-h, -h), (h, -h), (h, h), (-h, h)], color="muted", width=0.5, closed=True)
    for s in FIELD:
        x, y = xy(s["ra"], s["dec"])
        if abs(x) < h - 0.05 and abs(y) < h - 0.05:
            c.point((x, y), color="ink", r=r_dot(s["phot_g_mean_mag"]))
    pts = []
    for yr in YEARS:
        dt = yr - 2016
        pts.append((-B["pmra"] * dt / 60000, B["pmdec"] * dt / 60000))
    c.path(pts, color="accent", width=0.6, dash="dotted")
    for yr, p in zip(YEARS, pts):
        c.point(p, color="accent", r=2.2)
        c.text(p, str(yr), pos="right", gap=4, halo=True)
    p = (2.5, -2.5)
    c.path([p, (p[0], p[1] + 0.8)], color="muted", width=0.5, arrow="->")
    c.path([p, (p[0] - 0.8, p[1])], color="muted", width=0.5, arrow="->")
    c.text((p[0], p[1] + 0.8), "N", pos="above", gap=1, color="mutedtext")
    c.text((p[0] - 0.8, p[1]), "E", pos="left", gap=1, color="mutedtext")
    c.text((0, -h), "6 arcmin", pos="below", gap=3, color="mutedtext")
