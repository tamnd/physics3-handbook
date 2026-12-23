"""A1, Chapter 11, fig:hub-cosmic-web. A slice of the universe from the Sloan Digital Sky Survey (almeida2023,
york2000): the galaxies of SDSS DR18 with spectra within 1.25 degrees of the celestial equator, between RA 120 and
250 degrees, with redshift z below 0.07 (data/A1/sdss-slice). Each dot is a galaxy, drawn at its right ascension
(the angle) and its redshift (the distance from the vertex), as if the thin slice were laid flat. The program checks
the 5704 galaxies of the caption and the 130 degrees of the wedge.
"""

import math

from phb.figlib import figure, style

from _a1_11 import sdss

ZMAX = 0.07
S = [(r["ra"], r["z"]) for r in sdss() if r["z"] < ZMAX]
assert len(S) == 5704
RA0, RA1 = 120.0, 250.0
assert RA1 - RA0 == 130 and min(r for r, _ in S) >= RA0 and max(r for r, _ in S) <= RA1


def at(ra: float, z: float):
    """The vertex at the bottom, RA 185 degrees straight up, RA growing to the left as on the sky."""
    a = math.radians(90 + (ra - 185.0))
    return z * math.cos(a), z * math.sin(a)


ALT = ("A fan-shaped slice 130 degrees wide, with its point at the bottom, where we are, and arcs at redshifts "
       "0.035 and 0.07. Nearly six thousand tiny dots, the galaxies, are not spread evenly: they gather in "
       "long thin walls and threads and in dense knots, with empty holes between them, like a sponge or a web. "
       "The dots thin out towards the edge of the fan, where the survey sees only the brightest galaxies.")


@figure("a1-11-cosmic-web", size=(4.25, 2.6), aspect="equal", alt=ALT)
def web(c):
    for ra, z in S:
        c.point(at(ra, z), color="ink", r=0.25)
    for z in (0.035, 0.07):
        pts = [at(RA0 + k * (RA1 - RA0) / 60, z) for k in range(61)]
        c.path(pts, color="muted", width=style.CTRL)
        c.label(at(RA0, z), rf"z = {z:g}", pos="below right", size="footnotesize", color="mutedtext")
    for ra in (RA0, RA1):
        c.path([(0, 0), at(ra, ZMAX)], color="muted", width=style.CTRL)
    for ra in (150, 185, 220):
        c.text(at(ra, ZMAX * 1.1), rf"RA {ra}°", pos="center", size="footnotesize", color="mutedtext")
    c.text((0, 0), "Earth", pos="below", gap=2, size="footnotesize")
