"""A1, Chapter 7, fig:str-exr-foreshorten (exr:str-foreshorten). A round spot on the equator of the Sun, of radius
0.12 of the solar radius (far larger than a real spot), seen from the Earth at the longitudes 0, 30, 60 and 80
degrees from the central meridian, with the axis of the Sun in the plane of the sky (B0 = 0). Each copy is the
projection of a circle on the sphere: its outline is drawn point by point, so its width from east to west is
cos(psi) times the width at the centre.

The program checks the factors of the solution: the widths at 30, 60 and 80 degrees are 0.87, 0.50 and 0.17 of the
width at 0 (to 0.02, as the spot is not small).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

RS = 0.12          # the angular radius of the spot on the sphere, radians
LONS = (0, 30, 60, 80)


def outline(lon_deg: float) -> np.ndarray:
    """The outline on the disk (X west, Y north) of a circle of angular radius RS around the point at the longitude
    lon_deg on the equator, for the half that faces us."""
    lon = math.radians(lon_deg)
    centre = np.array([math.sin(lon), 0.0, math.cos(lon)])          # x west, y north, z towards the Earth
    e1 = np.array([math.cos(lon), 0.0, -math.sin(lon)])             # east-west on the sphere
    e2 = np.array([0.0, 1.0, 0.0])                                  # north
    pts = []
    for a in np.linspace(0, 2 * math.pi, 145):
        p = math.cos(RS) * centre + math.sin(RS) * (math.cos(a) * e1 + math.sin(a) * e2)
        pts.append((p[0], p[1]) if p[2] >= 0 else (p[0] / math.hypot(p[0], p[1]), p[1] / math.hypot(p[0], p[1])))
    return np.array(pts)


W0 = np.ptp(outline(0)[:, 0])
for lon, k in zip(LONS[1:], (0.87, 0.50, 0.17)):
    assert abs(np.ptp(outline(lon)[:, 0]) / W0 - k) < 0.02, (lon, np.ptp(outline(lon)[:, 0]) / W0)

ALT = ("The disk of the Sun with its equator drawn across it and four copies of one round spot on the equator, at "
       "longitudes 0, 30, 60 and 80 degrees towards the right-hand edge. The spot at the centre is a circle; the "
       "others are narrower ovals, squeezed from side to side, and the one at 80 degrees is a thin sliver near the "
       "edge.")


@figure("a1-07-exr-foreshorten", size=(WIDE, 2.3), alt=ALT)
def foreshorten(c):
    c.view(-1.15, 1.35, -1.1, 1.15)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.95))
    c.segment((-1, 0), (1, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, -1), (0, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.text((0, 1.0), "N", pos="above", gap=2)
    c.text((1.0, 0.0), "W", pos="right", gap=6)
    for lon in LONS:
        c.polygon([tuple(p) for p in outline(lon)], fill=tint("ink", 0.35), color="ink", width=style.CONSTR)
        x = math.sin(math.radians(lon))
        if lon == 60:
            c.text((x, RS + 0.04), f"{lon}°", pos="above", gap=2)
        elif lon == 80:
            c.segment((x, -RS - 0.02), (1.06, -RS - 0.12), color="muted", width=style.CONSTR)
            c.text((1.06, -RS - 0.12), f"{lon}°", pos="below right", gap=1)
        else:
            c.text((x, -RS - 0.04), f"{lon}°", pos="below", gap=2)
