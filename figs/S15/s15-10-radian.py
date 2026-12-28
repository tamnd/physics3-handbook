"""S15, Chapter 10, fig:rot-radian, the still of the moving figure rot-radian. A circle of radius r about its
centre O. One radius lies along the line to the right; a second radius is turned counterclockwise from it through
one radian, so that the arc between their ends, in the accent, is as long as the radius: s = r. The start numbers
of the moving version are _s15_10a.RAD_R (the radius, 1 unit of the drawing) and RAD_THETA (1 rad); the reader
turns the second radius, and the arc and the angle, in radians and in degrees, update.
"""

import math

from _s15_10a import RAD_R, RAD_THETA, unit

from phb.figlib import figure, style

DEG = math.degrees(RAD_THETA)
O = (0.0, 0.0)

ALT = ("A circle with its centre O marked by a dot. One radius runs from O to the right, marked r, and a second "
       "radius runs from O up and to the right, also marked r, at an angle of about 57 degrees to the first. The "
       "arc of the circle between the ends of the two radii is drawn thick in colour and marked s equals r. The "
       "angle at O between the radii is marked 1 rad.")


@figure("s15-10-radian", size=(2.3, 2.2), alt=ALT)
def radian(c):
    c.circle(O, RAD_R, color="ink", width=style.VECTOR)
    c.arc(O, RAD_R, 0.0, DEG, color="accent", width=2 * style.CURVE)
    e1, e2 = RAD_R * unit(0.0), RAD_R * unit(DEG)
    c.segment(O, tuple(e1), color="ink", width=style.CURVE)
    c.segment(O, tuple(e2), color="ink", width=style.CURVE)
    c.point(O, "O", pos="below left")
    c.point(tuple(e1), r=1.4)
    c.point(tuple(e2), r=1.4)
    c.label(tuple(0.6 * e1), "r", pos="below")
    c.label(tuple(0.6 * e2), "r", pos=DEG + 90)
    c.label(tuple(RAD_R * unit(DEG / 2)), "s = r", pos=DEG / 2, color="accent", gap=4)
    c.angle(O, tuple(e1), tuple(e2), label=r"1\ \mathrm{rad}", r=20)
