"""F4, Chapter 12, fig:tns-axes. One wind in two sets of axes, drawn to 0.1 units per m/s.

(a) The axes east (x1) and north (x2) and the wind of 10.0 m/s from the north, v = (0, -10.0). (b) The same wind
with the axes of a runway that points 30 degrees east of north, x'1 along it at phi = 60 degrees from east and x'2
to its left; the runway is a grey strip under the axes, the old axes faint. The components v'1 = -8.66 and
v'2 = -5.00 (asserted in _f4_12) are drawn as thin arrows along the new axes with dashed projections. The moving
figure interactive/tns-turn draws panel (b) for any phi.
"""

import math

import numpy as np

from _f4_12 import PHI, V, VP

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

K = 0.1
assert [round(x, 2) for x in VP] == [-8.66, -5.00]

ALT = ("(a) Two axes, x 1 to the east and x 2 to the north, and the wind as an arrow from the origin pointing south, "
       "10 metres per second from the north. (b) The same arrow with a second pair of axes turned by 60 degrees, x 1 "
       "prime along a runway that points 30 degrees east of north and x 2 prime to its left. Dashed lines from the "
       "tip of the wind drop onto the new axes, and two thin arrows along them give its components, minus 8.66 "
       "along the runway and minus 5.00 across it.")


def axis(c, e, name, length=1.25, color="ink", width=style.AXIS):
    e = np.asarray(e, float)
    c.path([-0.25 * e, length * e], color=color, width=width, arrow="->")
    if name:
        c.label(length * e, name, pos=math.degrees(math.atan2(e[1], e[0])), gap=2)


@figure("f4-12-axes", size=(FULL, 2.3), panels=2, alt=ALT)
def axes(a, b):
    axis(a, (1, 0), "x_1")
    axis(a, (0, 1), "x_2")
    a.text((1.25, 0), "east", pos="below left", size="small")
    a.text((0, 1.25), "north", pos="left", size="small")
    a.arrow((0, 0), K * V, color="accent", width=style.CURVE)
    a.label(K * V, "\\mathbf{v}", pos="right", gap=3)
    a.caption = "east and north"

    t = math.radians(PHI)
    e1 = np.array([math.cos(t), math.sin(t)])
    e2 = np.array([-math.sin(t), math.cos(t)])
    w = 0.16
    strip = [-1.25 * e1 - w * e2, 1.25 * e1 - w * e2, 1.25 * e1 + w * e2, -1.25 * e1 + w * e2]
    b.path(strip, color=None, closed=True, fill=tint("ink", 0.88))
    axis(b, (1, 0), "", length=1.1, color="light")
    axis(b, (0, 1), "", length=1.1, color="light")
    axis(b, e1, "x'_1")
    axis(b, e2, "x'_2")
    b.arrow((0, 0), K * V, color="accent", width=style.CURVE)
    b.label(K * V, "\\mathbf{v}", pos="right", gap=3)
    ph.components(b, (0, 0), K * V, labels=("v'_1", "v'_2"), axis=PHI, pos=("below left", "right"))
    b.arc((0, 0), 0.45, 0, PHI, color="ink", width=style.CTRL)
    b.label(0.45 * np.array([math.cos(t / 2), math.sin(t / 2)]), "\\phi", pos="right", gap=2)
    b.caption = "the runway axes"
