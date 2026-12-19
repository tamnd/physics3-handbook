"""M1, Chapter 12, fig:catch-up. A phasing orbit: to catch up on a circle, burn backward.

The numbers of ex:catch-up: a circle of radius r = 6778 km (GM of the Earth from IAU 2015) and a gap of 50 km. The
chaser A must gain 50 km in one turn, so its phasing ellipse has the period T - 50 km / v and the semi-major axis
a' = r (T'/T)^(2/3). The program computes the backward burn (3.0 m/s) and the dip of the periapsis below the circle,
r - (2 a' - r) = 10.6 km, and checks them against the text. The drawing is in units of r with the dip drawn 100
times too large, and the gap of 50 km drawn as an angle of 25 degrees. The motion is counterclockwise.
"""

import math

from _m1_12 import GM_E, conic

from phb.figlib import figure, style

R = 6.778e6
V = math.sqrt(GM_E / R)
T = 2 * math.pi * R / V
TP = T - 50e3 / V
AP = R * (TP / T) ** (2 / 3)
DV = V - math.sqrt(GM_E * (2 / R - 1 / AP))
DIP = R - (2 * AP - R)
assert abs(DV - 3.0) < 0.05 and abs(DIP / 1e3 - 10.6) < 0.05 and abs(T - 5553.5) < 0.5
D = 100 * DIP / R                       # the dip in the drawing, in units of r
E = D / (2 - D)
P = (1 - D) * (1 + E)                   # periapsis 1 - D on the left, apoapsis 1 on the right
GAP = math.radians(25)

ALT = ("A circle, the common orbit, with a dot A on its right side and a dot B a little farther along it, "
       "counterclockwise. A coloured ellipse touches the circle at A from inside and dips below it on the left. A "
       "short arrow at A points backward, against the motion. A small mark on the left shows the dip of the ellipse "
       "below the circle.")


@figure("m1-12-catch-up", size=(2.9, 2.6), alt=ALT)
def catch_up(c):
    c.view(-1.45, 1.75, -1.3, 1.3)
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    c.path(conic(P, E, w=math.pi), color="accent", width=style.CURVE)
    c.point((0, 0), r=2.4)
    c.arc((0, 0), 1.12, 55, 80, color="muted", width=style.CTRL, arrow="->")
    c.arrow((1.0, 0.0), (1.0, -0.45), color="ink", width=style.CURVE, label=r"\Delta v", pos="right")
    c.point((1.0, 0.0), "A", pos="above right")
    c.point((math.cos(GAP), math.sin(GAP)), "B", pos="above right")
    c.arrow((-1.0 + D, 0), (-1.0, 0), color="ink", width=style.CTRL, both=True)
    c.label((-1.0, 0), r"10.6\ \mathrm{km}", pos="left")
