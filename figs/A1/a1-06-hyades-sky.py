"""A1, Chapter 6, fig:dst-hyades-sky. The Hyades on the sky, north up and east to the left: the 514 members that have a
parallax in Gaia DR3 as dots, the proper motions of the 63 brighter than G = 8 as arrows, and the convergent point
towards which all the motions point. The lines from eight stars to the convergent point are dashed.

The data are those of data/A1/gaia-dr3-hyades. The map is the gnomonic projection about RA 78, Dec +13 degrees, in
degrees, in which every great circle is a straight line. Each arrow is the path along the great circle over 80 000
years at the present proper motion. The convergent point is the direction nearest to all the great circles of the
proper motions (_a1_06.convergent_point), RA 97.3, Dec +7.0 degrees; the motions of the members scatter about the
directions to it by 0.9 degrees (rms). The program checks these numbers.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import FULL, figure

H = k.hyades()
CP = k.convergent_point(H)
assert (round(CP[0], 1), round(CP[1], 1)) == (97.3, 7.0)
OFF = np.array([k.pa_off(s, CP) for s in H])
assert round(math.sqrt((OFF ** 2).mean()), 1) == 0.9
BRIGHT = [s for s in H if s["phot_g_mean_mag"] < 8]
assert len(BRIGHT) == 63
C0 = (78.0, 13.0)
T_YR = 80000.0
DASHED = sorted(BRIGHT, key=lambda s: s["phot_g_mean_mag"])[:8]


def xy(ra: float, dec: float) -> np.ndarray:
    return np.array(k.tangent(ra, dec, *C0))


def moved(s: dict, t: float) -> tuple[float, float]:
    """The place of the star after t years along the great circle of its proper motion."""
    e, n = k.east_north(s["ra"], s["dec"])
    mu = k.pm_total(s)
    tv = (s["pmra"] * e + s["pmdec"] * n) / mu
    a = math.radians(mu / 3.6e6 * t)
    return k.radec(math.cos(a) * k.unit(s["ra"], s["dec"]) + math.sin(a) * tv)


ALT = ("A map of the sky, north up and east to the left, about 50 degrees wide. On the right, the Hyades: about 500 "
       "dots, crowded in the middle and thinning out over some 30 degrees. Accent arrows on the brighter stars all "
       "point to the lower left, and dashed lines continued from eight of them meet at one point on the far left, "
       "marked with a cross: the convergent point, about 30 degrees from the centre of the cluster.")


@figure("a1-06-hyades-sky", size=(FULL, 2.9), alt=ALT)
def hyades_sky(c):
    cp = xy(*CP)
    c.view(-25.0, 23.0, -16.0, 16.0)
    for s in DASHED:
        c.path([xy(s["ra"], s["dec"]), cp], color="muted", width=0.5, dash="dashed")
    for s in H:
        c.point(xy(s["ra"], s["dec"]), color="ink", r=0.8 if s["phot_g_mean_mag"] > 8 else 1.4)
    for s in BRIGHT:
        c.arrow(xy(s["ra"], s["dec"]), xy(*moved(s, T_YR)), color="accent", width=0.8)
    c.path([cp + (-0.8, -0.8), cp + (0.8, 0.8)], color="ink", width=1.0)
    c.path([cp + (-0.8, 0.8), cp + (0.8, -0.8)], color="ink", width=1.0)
    c.text(cp, "convergent point", pos="below", gap=8)
    p = (-22.0, 10.0)
    c.path([p, (p[0], p[1] + 3.0)], color="muted", width=0.5, arrow="->")
    c.path([p, (p[0] - 3.0, p[1])], color="muted", width=0.5, arrow="->")
    c.text((p[0], p[1] + 3.0), "N", pos="above", gap=1, color="mutedtext")
    c.text((p[0] - 3.0, p[1]), "E", pos="left", gap=1, color="mutedtext")
    c.path([(14.0, -14.5), (19.0, -14.5)], color="ink", width=0.6)
    c.text((16.5, -14.5), "5°", pos="above", gap=2)
