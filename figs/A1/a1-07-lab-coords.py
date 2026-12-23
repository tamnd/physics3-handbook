"""A1, Chapter 7, fig:str-lab-coords. How the lab reads the latitude phi and the longitude psi of a spot from its place
on the disk. a, the disk as SDO sees it, north up and west to the right, with the axis of the Sun in the plane of the
sky (the tilt B0 taken as zero): circles of latitude every 30 degrees are straight lines, meridians every 30 degrees
are half ellipses. A spot at X, Y (in radii) lies at phi = asin Y. b, the Sun seen from above its north pole: the spot
turns on a circle of radius cos phi, and at the longitude psi from the central meridian it lies X = cos phi sin psi
from the axis, as seen from the Earth below; psi is drawn at 40 degrees so that the angle can be seen. The spot is 13664 on 8 May 2024 (X = 0.156, Y = -0.306).

The program checks the formulas of the text on that spot: phi = -17.8 degrees, psi = 9.4 degrees.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_07 import lab_spots

S = [s for s in lab_spots() if s["date"] == "2024-05-08"][0]
X, Y = S["x"], S["y"]
PHI = math.asin(Y)
PSI = math.asin(X / math.cos(PHI))
assert abs(math.degrees(PHI) + 17.8) < 0.05 and abs(math.degrees(PSI) - 9.4) < 0.05

ALT = ("Two drawings. a, a circle for the disk of the Sun, with N at the top and W at the right. Horizontal lines "
       "across it are circles of latitude, and curved lines from top to bottom are meridians; the straight vertical "
       "one in the middle is the central meridian. A dot below and right of the centre is the spot. Its distance to "
       "the right of the central meridian is marked X, and its distance below the equator Y. b, the Sun seen from "
       "above the north pole: a large circle and, inside it, a dashed smaller circle on which the spot turns. The "
       "Earth is far below. The spot sits on the dashed circle at the angle psi from the line towards the Earth, "
       "and its distance from that line is X.")


@figure("a1-07-lab-coords", size=(FULL, 2.45), panels=2, alt=ALT)
def coords(a, b):
    a.view(-1.25, 1.35, -1.25, 1.35)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    for lat in (-60, -30, 30, 60):
        y = math.sin(math.radians(lat))
        h = math.cos(math.radians(lat))
        a.segment((-h, y), (h, y), color="muted", width=style.CONSTR)
    a.segment((-1, 0), (1, 0), color="muted", width=style.CTRL)
    ys = np.linspace(-1, 1, 121)
    for lon in (-60, -30, 30, 60):
        a.path(np.stack([math.sin(math.radians(lon)) * np.sqrt(1 - ys ** 2), ys], axis=1), color="muted",
               width=style.CONSTR)
    a.segment((0, -1), (0, 1), color="muted", width=style.CTRL)
    a.text((0, 1.0), "N", pos="above", gap=2)
    a.text((1.0, 0), "W", pos="right", gap=2)
    a.text((0.5, 0.0), "equator", pos="above", gap=1, size="small")
    a.arrow((0, Y), (X, Y), color="ink", width=style.VECTOR, both=True)
    a.label((X / 2, Y), "X", pos="below", gap=2)
    a.arrow((0.6, 0), (0.6, Y), color="ink", width=style.VECTOR, both=True)
    a.label((0.6, Y / 2), "Y", pos="right", gap=2)
    a.segment((0.6, Y), (X, Y), color="muted", width=style.CONSTR, dash="dashed")
    a.point((X, Y), color="accent", r=2.4)
    a.caption = "the disk, seen from the Earth"

    b.view(-1.25, 1.35, -1.55, 1.05)
    b.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    rc = math.cos(PHI)
    b.circle((0, 0), rc, color="muted", width=style.CTRL, dash="dashed")
    b.segment((0, 0), (0, -1.45), color="muted", width=style.CTRL)
    b.arrow((0, -1.2), (0, -1.45), color="ink", width=style.VECTOR)
    b.text((0, -1.45), "to the Earth", pos="right", gap=4)
    # draw psi larger so that the angle can be seen: the true 9.4 degrees is shown at 40
    show = math.radians(40)
    q = (rc * math.sin(show), -rc * math.cos(show))
    b.segment((0, 0), q, color="ink", width=style.VECTOR)
    b.angle((0, 0), (0, -1), q, label="\\psi", r=20)
    b.arrow((0, q[1]), q, color="ink", width=style.VECTOR, both=True)
    b.label((q[0] / 2, q[1]), "X", pos="below", gap=2)
    b.point(q, color="accent", r=2.4)
    b.label((rc * math.sin(math.radians(-50)), -rc * math.cos(math.radians(-50))), "\\cos\\phi", pos="below left",
            gap=2)
    b.text((0.0, 0.0), "N pole", pos="above", gap=3)
    b.point((0, 0), r=1.4)
    b.caption = "from above the north pole"
