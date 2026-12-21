"""A1, Chapter 1, fig:sky-exr-rise-azimuth. The east half of the horizon of Hanoi seen from above, north up and east
on the right, with the points where the Sun rises at the June solstice, at the equinoxes and at the December
solstice, and the azimuth A of the June point, measured from the north toward the east.

The points are placed with cos A = sin(delta) / cos(phi) of the exercise, delta = +23.44, 0 and -23.44 degrees,
phi = 21.03 degrees (centre of the Sun on the horizon, no refraction): A = 64.8, 90 and 115.2 degrees. The figure
gives no number, since the exercise asks for A.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure, style

LAT = 21.0285
EPS = 23.44
# (name, declination, place of the label)
RISES = [("June solstice", EPS, "right"), ("equinoxes", 0.0, "right"), ("December solstice", -EPS, "right")]


def rise_az(dec):
    return math.degrees(math.acos(math.sin(math.radians(dec)) / math.cos(math.radians(LAT))))


AZ = [rise_az(d) for _, d, _ in RISES]
assert [round(a, 1) for a in AZ] == [64.8, 90.0, 115.2]
# the same azimuth from the helper, at the moment the centre of the Sun rises on 21 June 2027 (sun-paths: 64.79)
assert abs(AZ[0] - 64.79) < 0.05


def at(az, r=1.0):
    """The point of the plan (x east, y north) at the azimuth az and the distance r from the observer."""
    a = math.radians(az)
    return np.array([r * math.sin(a), r * math.cos(a)])


ALT = ("A plan of the horizon of Hanoi seen from above, north up and east on the right. The observer stands at the "
       "centre of a circle, the horizon, whose east half is drawn thick. Three small suns sit on the east half: "
       "the rising point at the June solstice, north of east; at the equinoxes, due east; and at the December "
       "solstice, as far south of east as the June point is north of it. A line runs from the observer to the "
       "north point and another to the June rising point, and the angle between them, measured from the north "
       "toward the east, is marked A.")


@figure("a1-01-exr-rise-azimuth", size=(WIDE, 2.7), alt=ALT)
def exr_rise_azimuth(c):
    O = np.array([0.0, 0.0])
    t = np.linspace(0, 360, 361)
    c.path([at(a) for a in t], color="ink", width=style.CONSTR, closed=True)
    c.path([at(a) for a in t[:181]], color="ink", width=k.HORIZON)
    for az, name, pos in ((0, "N", "above"), (180, "S", "below"), (270, "W", "left")):
        c.segment(at(az, 0.94), at(az, 1.06), color="ink", width=style.CONSTR)
        c.text(at(az, 1.06), name, pos=pos, gap=2)
    c.text(at(90, 0.94), "E", pos="above left", gap=2)
    c.segment(O, at(0), color="ink", width=style.VECTOR)
    for (name, dec, pos), az in zip(RISES, AZ):
        c.segment(O, at(az), color="ink", width=style.VECTOR, dash="solid" if dec > 0 else "dashed")
        c.point(at(az), r=2.0, color="accent")
        k.sun(c, at(az, 1.2), r=0.06, ray=0.04)
        c.text(at(az, 1.2), name, pos=pos, gap=9)
    c.angle(O, at(AZ[0]), at(0), "A", r=26)
    c.point(O, r=2.2)
    c.text(O, "observer", pos="below left", gap=3)
