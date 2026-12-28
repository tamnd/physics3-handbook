"""F4, Chapter 12, fig:tns-exr-runway. The runway of exr:tns-crosswind and the wind.

The runway runs east and west, and the aircraft land on it heading west. The wind of 12.0 m/s comes from 300
degrees, measured clockwise from north: it is drawn as an arrow along the line from 300 degrees toward the middle of
the runway, 0.85 units long. A dashed line points north from the middle, and an arc from it, clockwise through 300
degrees, ends on the line the wind comes along.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

FROM, WIND = 300.0, 12.0
D = np.array([math.sin(math.radians(FROM)), math.cos(math.radians(FROM))])
assert [round(x, 3) for x in WIND * D] == [-10.392, 6.0]

ALT = ("A runway drawn as a grey strip running across the page, west to the left and east to the right, with an "
       "arrow along it pointing west, the way the aircraft land. A dashed line points north from the middle of the "
       "runway. The wind, 12.0 metres per second, is an arrow that comes from the upper left, 30 degrees above "
       "west, toward the middle. An arc from the north line, going clockwise almost all the way round, ends on the "
       "line of the wind and is marked 300 degrees.")


@figure("f4-12-exr-runway", size=(WIDE, 1.9), alt=ALT)
def runway(c):
    w, h = 1.5, 0.15
    c.path([(-w, -h), (w, -h), (w, h), (-w, h)], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.8))
    c.arrow((0.9, 0), (-0.9, 0), color="ink", width=style.VECTOR)
    c.text((-w, 0), "west", pos="left", size="small")
    c.text((w, 0), "east", pos="right", size="small")
    c.path([(0, 0), (0, 0.8)], color="muted", width=style.CTRL, dash="dashed")
    c.text((0, 0.8), "north", pos="above", size="small")
    c.path([0.3 * D, 1.45 * D], color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(1.45 * D, 0.6 * D, color="accent", width=style.CURVE)
    c.label(1.45 * D, "12.0\\,\\mathrm{m/s}", pos="above", gap=3)
    a1 = 90.0 - FROM + 360.0
    c.arc((0, 0), 0.36, a1, 90.0, color="ink", width=style.CTRL, arrow="<-")
    c.label(0.36 * np.array([math.cos(math.radians(-60)), math.sin(math.radians(-60))]), "300^\\circ", pos=-60,
            size="small", gap=2)
