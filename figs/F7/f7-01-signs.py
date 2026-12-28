"""F7, Chapter 1, fig:rdp-signs, Section 2 (signs and sixtieths). The twelve signs of the zodiac as sectors of 30
degrees of ecliptic longitude, counted anticlockwise (east) from the spring equinox at 0 degrees. Regulus, at Leo
2 degrees 30 minutes in Ptolemy's catalogue (Peters and Knobel 1915, page 37), is at 4 x 30 + 2.5 = 122.5 degrees."""

import math

from phb.figlib import figure

SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpius", "Sagittarius", "Capricornus",
         "Aquarius", "Pisces"]
REG = SIGNS.index("Leo") * 30 + 2 + 30 / 60
assert REG == 122.5
R = 1.0
NEAR_POLE = {75: "above right", 105: "above left", 255: "below left", 285: "below right"}

ALT = ("A circle divided into twelve equal sectors, labelled with the names of the signs from Aries to Pisces, "
       "counted anticlockwise from a point marked spring equinox at 0 degrees. Ticks mark 90, 180 and 270 degrees. "
       "A dot in the sector of Leo, a little past its start, is labelled Regulus, 122.5 degrees.")


def at(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


@figure("f7-01-signs", size=(3.4, 3.0), aspect="equal", alt=ALT)
def signs(c):
    c.circle((0, 0), R, color="ink", width=0.8)
    for k in range(12):
        c.segment((0, 0), at(R, 30 * k), color="muted", width=0.4)
        mid = 30 * k + 15
        side = NEAR_POLE.get(mid, mid)   # the four names beside 90 and 270 degrees lean away from the axis
        c.text(at(R + 0.04, mid), SIGNS[k], pos=side, gap=1.5)
    for deg, word, side in ((90, "90°", "below right"), (180, "180°", "below right"), (270, "270°", "above right")):
        c.segment(at(R - 0.06, deg), at(R + 0.06, deg), color="ink", width=0.6)
        c.text(at(R - 0.05, deg), word, pos=side, gap=2.0)   # beside the radius, not on it
    c.point(at(R, 0), color="ink", r=2.2)
    c.text(at(R, 0), "spring equinox, 0°", pos="right", gap=4.0)   # outside the circle
    c.arc((0, 0), 0.3, 0, REG, color="accent", width=0.8, arrow="->")
    c.segment((0, 0), at(R, REG), color="accent", width=0.8)
    c.point(at(0.62, REG), color="accent", r=2.2)
    c.text(at(0.62, REG), "Regulus, 122.5°", pos="right", gap=3.0, color="accent", halo=True)
