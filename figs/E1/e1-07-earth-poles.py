"""E1, Chapter 7, fig:mag-earth-poles. The geographic north of the Earth is near a south pole of its dipole.

The field lines are those of a dipole, r = L cos^2(latitude), tilted by 9.2 degrees from the axis of rotation: the
dipole pole of IGRF-14 for 2026.0 is at 80.83 N (data/E1/igrf-site). Outside the Earth the field goes from the south
half to the north half, so the moment of the dipole points south. A bar magnet that makes this field has its south
pole toward the geographic north. The needle of a compass is a magnet with its north end along B, so it points
north: its north pole is pulled toward a south pole. Not to scale.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from _e1_07 import dipole_line, line_arrow

TILT = math.radians(90 - 80.83)
ROT = np.array([[math.cos(TILT), -math.sin(TILT)], [math.sin(TILT), math.cos(TILT)]])

# the lines run from the south half (z < 0) to the north half: the order of the points of dipole_line
p = dipole_line(2.0)
assert p[0, 1] < 0 < p[-1, 1]

ALT = ("The Earth as a circle with its axis of rotation drawn vertical and the geographic north at the top. Field "
       "lines in loops leave the south half of the Earth and enter the north half, with arrows that point toward the "
       "north. The loops are tilted a little from the axis. Inside the Earth a bar magnet is drawn along the tilted "
       "axis of the loops, with its S end near the geographic north and its N end near the geographic south. A "
       "compass needle at the side of the Earth points along the field lines, with its north end toward the top.")


@figure("e1-07-earth-poles", size=(WIDE * 0.8, 2.8), alt=ALT)
def earth_poles(c):
    for L in (1.7, 2.6):
        for s in (1, -1):
            pts = (dipole_line(L) * np.array([s, 1])) @ ROT.T
            c.curve(pts, color="accent", width=style.VECTOR)
            line_arrow(c, pts, at=0.5)
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("ink", 0.93))
    # the axis of rotation and the geographic poles
    c.segment((0, -1.25), (0, 1.25), color="muted", width=style.CONSTR, dash="dashed")
    c.text((0, 1.3), "geographic north", pos="above", size="footnotesize")
    c.text((0, -1.3), "geographic south", pos="below", size="footnotesize")
    # the bar magnet along the tilted axis: S toward the north
    u = ROT @ np.array([0.0, 1.0])
    n = np.array([-u[1], u[0]])
    w, h = 0.13, 0.55
    top = [h * u + w * n, h * u - w * n, -w * n, w * n]
    bot = [-h * u + w * n, -h * u - w * n, -w * n, w * n]
    c.polygon(top, fill="white", color="ink", width=style.CTRL)
    c.polygon(bot, fill=tint("ink", 0.6), color="ink", width=style.CTRL)
    c.text(0.33 * u, "S", pos="center", size="footnotesize")
    c.text(-0.33 * u, "N", pos="center", size="footnotesize", color="white")
    # a compass needle on the left side of the Earth, its north end (black) along B, toward the north
    q = np.array([-1.32, 0.0])
    c.polygon([q + (0, 0.22), q + (0.05, 0), q + (-0.05, 0)], fill="black", color="ink", width=style.CTRL)
    c.polygon([q + (0, -0.22), q + (0.05, 0), q + (-0.05, 0)], fill="white", color="ink", width=style.CTRL)
    c.label(q + (0, 0.22), "N", pos="above left", size="footnotesize")
