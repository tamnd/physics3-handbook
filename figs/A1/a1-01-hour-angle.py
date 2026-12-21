"""A1, Chapter 1, fig:sky-hour-angle. The sky seen from above the north celestial pole P, from outside the sphere:
the celestial equator is a circle about P and the meridian is the line from P toward the south. Seen from here the
sky turns clockwise, toward the west. The hour angle H of a star X is measured west (clockwise) from the meridian,
the right ascension alpha east (counterclockwise) from the vernal equinox V, and their sum is the hour angle of V,
the local sidereal time theta_L (eq:sky-hour-angle).

The drawing takes theta_L = 135 degrees (9 h), alpha = 85 degrees and so H = 50 degrees.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure

THETA, RA = 135.0, 85.0
HA = THETA - RA
MER = -90.0                          # the direction of the meridian on the page: down, toward the south
ANG_X = MER - HA                     # west is clockwise
ANG_V = MER - THETA
# alpha is the counterclockwise angle from V to X
assert abs((ANG_X - ANG_V) % 360 - RA) < 1e-9 and abs(HA - 50.0) < 1e-9


def u(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


ALT = ("A circle is the celestial equator seen from above the north celestial pole P, at its centre. A line from P "
       "straight down is the meridian, toward the south. The sky turns clockwise in this view, toward the west. A "
       "star X is 50 degrees clockwise from the meridian: its hour angle H. The vernal equinox V is 135 degrees "
       "clockwise from the meridian: the local sidereal time theta L. From V counterclockwise, east, to X is the "
       "right ascension alpha, 85 degrees, so H plus alpha equals theta L.")


@figure("a1-01-hour-angle", size=(WIDE, 3.0), alt=ALT)
def hour_angle(c):
    P = np.zeros(2)
    c.circle(P, 1.0, color="ink", width=0.5, dash="dashed")
    c.segment(P, 1.3 * u(MER), color="ink", width=0.8)
    c.text(1.3 * u(MER), "meridian, toward the south", pos="below", gap=1.5)
    c.segment(P, u(ANG_X), color="muted", width=0.4)
    c.segment(P, u(ANG_V), color="muted", width=0.4)
    # the three angles
    c.arc(P, 0.42, ANG_X, MER, color="ink", width=0.8, arrow="<-")
    c.label(0.42 * u((ANG_X + MER) / 2), "H", pos=(ANG_X + MER) / 2, gap=2.5, halo=True)
    c.arc(P, 0.62, ANG_V, ANG_X, color="ink", width=0.8, arrow="->")
    c.label(0.62 * u((ANG_V + ANG_X) / 2), r"\alpha", pos=(ANG_V + ANG_X) / 2, gap=2.5, halo=True)
    c.arc(P, 1.18, ANG_V, MER, color="accent", width=1.2, arrow="<-")
    c.label(1.18 * u((ANG_V + MER) / 2), r"\theta_\mathrm{L}", pos=(ANG_V + MER) / 2, gap=2.5,
            color="accent")
    # the turning of the sky, clockwise
    c.arc(P, 1.18, 20, 60, color="muted", width=0.8, arrow="<-")
    c.text(1.18 * u(40), "the sky turns west", pos=40, gap=3, color="muted")
    c.point(P, r=1.8)
    c.label(P, "P", pos="above right", gap=2.5)
    c.point(u(ANG_X), r=2.6)
    c.label(u(ANG_X), "X", pos=ANG_X + 135, gap=4)          # inside the circle, clear of the arc of theta_L
    c.point(u(ANG_V), r=1.8)
    c.label(u(ANG_V), "V", pos=ANG_V + 225, gap=3)
    c.text(u(-25), "celestial equator", pos=-25, gap=3)
