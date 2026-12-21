"""A1, Chapter 1, fig:sky-exr-thuban. The circle of the north celestial pole about the pole of the ecliptic.

A map of the sky about the north pole of the ecliptic, as seen from inside the sphere: the distance from the centre
is the angle from the pole of the ecliptic, and the ecliptic longitude grows clockwise, with the pole of today at the
top. The places are J2000 (Bright Star Catalogue; Thuban is of magnitude 3.65 and not in the list of the helper), turned
to ecliptic coordinates with the obliquity of the helper. The program checks the numbers of the exercise: Thuban is
23.64 degrees from the pole of the ecliptic and Vega 28.27 degrees; the circle of the pole has the radius 23.44.
"""

import math

import _a1_01 as k
import numpy as np

from phb.figlib import figure

EPS = k.OBLIQUITY


def ecl(ra: float, dec: float) -> tuple[float, float]:
    """Ecliptic longitude and the angle from the north pole of the ecliptic, in degrees, of a place (ra, dec)."""
    a, d, e = math.radians(ra), math.radians(dec), math.radians(EPS)
    x = math.cos(d) * math.cos(a)
    y = math.cos(d) * math.sin(a) * math.cos(e) + math.sin(d) * math.sin(e)
    z = -math.cos(d) * math.sin(a) * math.sin(e) + math.sin(d) * math.cos(e)
    return math.degrees(math.atan2(y, x)) % 360, 90 - math.degrees(math.asin(z))


def page(lam: float, r: float) -> np.ndarray:
    """The point of the map: page angle 180 - lam, so that the longitude grows clockwise and 90 is at the top."""
    f = math.radians(180 - lam)
    return np.array([r * math.cos(f), r * math.sin(f)])


VEGA = k.star_by_name("Vega")
POLARIS = k.star_by_name("Polaris")
STARS = {"Thuban": ((211.0973, 64.3758), 3.65), "Vega": ((VEGA["ra_deg"], VEGA["dec_deg"]), VEGA["vmag"]),
         "Polaris": ((POLARIS["ra_deg"], POLARIS["dec_deg"]), POLARIS["vmag"])}
PL = {n: ecl(*p) for n, (p, _) in STARS.items()}
assert abs(PL["Thuban"][1] - 23.64) < 0.01 and abs(PL["Vega"][1] - 28.27) < 0.01
assert abs(EPS - 23.44) < 0.005
assert abs(ecl(0.0, 90.0)[0] - 90) < 1e-9 and abs(ecl(0.0, 90.0)[1] - EPS) < 1e-9

ALT = ("A round map of the sky about the north pole of the ecliptic, marked with a cross. A circle of radius 23.44 "
       "degrees, epsilon, is the path of the north celestial pole, which is at the top of the circle today, near "
       "Polaris, and moves round the circle anticlockwise on the map. Thuban lies 23.64 degrees from the pole of the "
       "ecliptic, a little outside the circle at the upper right, and Vega lies 28.27 degrees from it, outside the "
       "circle at the bottom.")


@figure("a1-01-exr-thuban", size=(3.7, 3.2), alt=ALT)
def exr_thuban(c):
    c.view(-31, 31, -33, 30)
    o = np.zeros(2)
    # the pole of the ecliptic
    c.path([(-1.2, 0), (1.2, 0)], color="ink", width=0.8)
    c.path([(0, -1.2), (0, 1.2)], color="ink", width=0.8)
    c.text((-1.6, 0), "pole of the ecliptic", pos="left", gap=1.5, halo=True)
    # the circle of the celestial pole and its radius
    c.circle(o, EPS, color="accent", width=1.0)
    rp = page(225, EPS)
    c.segment(o, rp, color="accent", width=0.5)
    c.label(rp * 0.55, r"\varepsilon", pos="above left", gap=1.5, halo=True, color="accent")
    # the pole today and its motion
    now = page(90, EPS)
    c.point(now, color="accent", r=2.0)
    c.text(now + (0, 1.0), "pole today", pos="above left", gap=2, halo=True)
    c.arc(o, EPS - 3.0, 100, 140, color="accent", width=0.8, arrow="->")
    c.text((1.0, 12.5), "motion of the pole", pos="below", gap=1, halo=True, color="accent")
    # the stars and their distances from the pole of the ecliptic
    for name, ((_, _), mag) in STARS.items():
        lam, r = PL[name]
        p = page(lam, r)
        k.star(c, p, mag)
        if name == "Polaris":
            c.text(p, name, pos="above right", gap=k.star_r(mag) + 1.5, halo=True)
            continue
        c.segment(o, p, color="muted", width=0.4, dash="dashed")
        side = "right" if name == "Thuban" else "left"
        c.text(p, name, pos=side, gap=k.star_r(mag) + 1.8, halo=True)
        c.label(0.62 * p, f"{r:.2f}^\\circ", pos="below right" if name == "Thuban" else "right", gap=2, halo=True)
