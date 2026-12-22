"""A1, Chapter 6, fig:dst-exr-ellipse. The path over a year of a model star on the far stars, for exr:dst-ellipse: a
star of parallax 0.200 arcseconds at the ecliptic latitude 30 degrees, so that the ellipse has the semi-axes 0.200
arcseconds along the ecliptic and 0.100 arcseconds across it (_a1_06.parallax_shift). East is on the left and the
north pole of the ecliptic up. The dots are the 21st day of each month of 2027; the star is at the ecliptic longitude
270 degrees.
"""

import math

import _a1_06 as k
from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

VARPI, BETA, LAM = 0.200, 30.0, 270.0
assert abs(VARPI * math.sin(math.radians(BETA)) - 0.100) < 1e-9

ALT = ("A graph of the path of a star on the sky over a year, with east on the left and north up, both axes in "
       "arcseconds from -0.3 to 0.3 with a grid every 0.1. The path is an ellipse centred on the origin, reaching "
       "0.2 arcseconds to the left and to the right and 0.1 arcseconds up and down. Twelve dots mark the months.")


@figure("a1-06-exr-ellipse", size=(HALF, 2.0), alt=ALT)
def exr_ellipse(c):
    f = ph.Frame(c, (-0.3, 0.3), (-0.3, 0.3), box=(0, 0, 2.0, 2.0))
    ticks = [-0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3]
    labels = ["0.3", "0.2", "0.1", "0", "0.1", "0.2", "0.3"]
    f.axes("", "", xticks=ticks, yticks=ticks, xticklabels=labels, yticklabels=[f"{t:.1f}" if t else "0" for t in ticks],
           over=0.0)
    pts = []
    for i in range(361):
        e, n = k.parallax_shift(i, LAM, BETA, VARPI)
        pts.append(f(-e, n))
    c.curve(pts)
    for m in range(1, 13):
        e, n = k.parallax_shift(k.sun_longitude(k.day_of(2027, m, 21)), LAM, BETA, VARPI)
        c.point(f(-e, n), color="ink", r=1.4)
    c.text(f(-0.3, -0.3), "east (″)", pos="below right", gap=12)
    c.text(f(0.3, -0.3), "west", pos="below left", gap=12)
    c.text(f(-0.3, 0.3), "north (″)", pos="above right", gap=3)
