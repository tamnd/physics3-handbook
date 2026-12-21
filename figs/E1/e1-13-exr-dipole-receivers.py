"""E1, Chapter 13, fig:emw-exr-dipole-receivers. A short vertical antenna and three receivers at the same distance
(exr:emw-dipole-receivers): A at 90 deg from the axis, C at 45 deg, B on the axis.
"""

import math

from phb.figlib import WIDE, figure, style

R = 2.0
PTS = {"A": 90, "C": 45, "B": 0}                    # angle from the axis of the antenna, in degrees
assert all(0 <= a <= 90 for a in PTS.values())

ALT = ("A short vertical antenna at the lower left on a ground line. A dashed quarter circle around it goes from a "
       "point A to its right, at the same height, through a point C at 45 degrees, to a point B straight above it. "
       "The angle of 45 degrees is marked at the antenna.")


@figure("e1-13-exr-dipole-receivers", size=(WIDE * 0.7, 2.1), aspect="equal", alt=ALT)
def exr_dipole_receivers(c):
    c.view(-0.7, 2.7, -0.45, 2.45)
    c.segment((-0.6, -0.25), (2.5, -0.25), color="muted", width=style.CONSTR)
    c.segment((0, -0.25), (0, 0.25), color="ink", width=style.CURVE)
    c.arc((0, 0), R, 0, 90, color="muted", width=style.CTRL, dash="dashed")
    for name, a in PTS.items():
        t = math.radians(90 - a)
        p = (R * math.cos(t), R * math.sin(t))
        c.point(p, r=2.4)
        c.label(p, name, pos={"A": "right", "C": "above right", "B": "above"}[name])
    t = math.radians(45)
    c.segment((0, 0), (R * math.cos(t), R * math.sin(t)), color="muted", width=style.CONSTR)
    c.angle((0, 0), (1, 0), (math.cos(t), math.sin(t)), label="45^\\circ", r=20)
