"""A1, Chapter 1, fig:sky-exr-arcturus. The daily circle of Arcturus (delta = 19.18 degrees) over Hanoi, seen from
above the north celestial pole P, as in fig:sky-hour-angle: the meridian is the line from P toward the south, the
sky turns clockwise (west), and Arcturus is drawn at the hour angle H = +30 degrees, west of the meridian
(exr:sky-arcturus). The circle has the radius cos(delta) of a sphere of radius 1 seen along the axis.

The program checks the answers of the exercise: h = 61.81 and A = 271.6 degrees at H = +30, and A = 88.4 at
H = -30 (helper altaz, phi = 21.03).
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

DEC, HA, PHI = 19.18, 30.0, 21.03
h, A = k.altaz(HA, DEC, PHI)
assert abs(h - 61.81) < 0.005 and abs(A - 271.6) < 0.05
h2, A2 = k.altaz(-HA, DEC, PHI)
assert abs(h2 - h) < 1e-9 and abs(A2 - 88.4) < 0.05

MER = -90.0                          # the meridian points down the page, toward the south
R = math.cos(math.radians(DEC))
ANG = MER - HA                       # west is clockwise in this view


def u(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


ALT = ("A circle about the north celestial pole P, seen from above the pole, is the daily path of Arcturus. A line "
       "from P straight down is the meridian, toward the south. The sky turns clockwise in this view, toward the "
       "west, which is on the left. Arcturus is on the circle 30 degrees clockwise from the meridian, at the hour "
       "angle H of plus 30 degrees, west of the meridian.")


@figure("a1-01-exr-arcturus", size=(WIDE, 2.6), alt=ALT)
def arcturus(c):
    P = np.zeros(2)
    c.circle(P, R, color="accent", width=1.2)
    c.segment(P, 1.3 * u(MER), color="ink", width=0.8)
    c.text(1.3 * u(MER), "meridian, toward the south", pos="below", gap=1.5)
    c.segment(P, R * u(ANG), color="muted", width=0.4)
    c.arc(P, 0.45, ANG, MER, color="ink", width=0.8, arrow="<-")
    c.label(0.45 * u(MER), r"H = +30^\circ", pos="right", gap=3)        # at the start of the arc, off the lines
    # the turning of the sky
    c.arc(P, R + 0.2, 70, 110, color="muted", width=0.8, arrow="<-")         # clockwise, over the top
    c.text((R + 0.2) * u(90), "the sky turns west", pos="above", gap=3, color="muted")
    c.text((-R - 0.15, 0), "west", pos="left", color="muted")
    c.text((R + 0.15, 0), "east", pos="right", color="muted")
    c.point(P, r=1.8)
    c.label(P, "P", pos="above right", gap=2.5)
    mag = k.star_by_name("Arcturus")["vmag"]
    k.star(c, R * u(ANG), mag)
    c.text(R * u(ANG), "Arcturus", pos=ANG, gap=k.star_r(mag) + 2)
    c.text(R * u(150), "daily circle of Arcturus", pos=150, gap=3, color="accent")
