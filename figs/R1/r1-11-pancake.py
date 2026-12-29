"""R1, Chapter 11, fig:emr-pancake. The field lines of a moving charge.

(a) A charge at rest: 16 field lines at equal angles, 22.5 degrees apart. (b) The same charge moving to the right at
0.9c, gamma = 2.29, at the moment it passes the centre. Each line keeps its place across the motion and comes closer
to the charge along it by 1/gamma, so a line at the angle a in (a) points at atan(gamma tan a) in (b): the line at
22.5 degrees turns to 43.5 and the one at 67.5 to 79.7. On the dashed circle, the arrows give the size of the field
by eq:emr-moving-charge: across the motion gamma = 2.29 times the field at rest E_0, along it 1/gamma^2 = 0.19 times.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BETA = 0.9
G = 1 / math.sqrt(1 - BETA ** 2)
R0, R = 0.1, 0.8   # the field lines run from R0 to R
L0 = 0.28          # the arrow of the field at rest on the circle of radius R


def turned(a: float, g: float) -> float:
    return math.atan2(math.sin(a), math.cos(a) / g)


def size(theta: float, beta: float) -> float:
    """E / E_0 on a circle about the charge, eq:emr-moving-charge."""
    return (1 - beta ** 2) / (1 - beta ** 2 * math.sin(theta) ** 2) ** 1.5


assert abs(G - 2.294) < 0.001
assert abs(math.degrees(turned(math.radians(22.5), G)) - 43.5) < 0.05
assert abs(math.degrees(turned(math.radians(67.5), G)) - 79.7) < 0.05
assert abs(size(math.pi / 2, BETA) - G) < 1e-12 and abs(size(0.0, BETA) - 1 / G ** 2) < 1e-12
assert abs(1 / G ** 2 - 0.19) < 0.001

ALT = ("Two drawings side by side, each with a charge at the centre, a dashed circle about it and 16 straight field "
       "lines that leave the charge. In the first, the charge at rest, the lines are spread evenly. An arrow "
       "labelled E zero points up from the top of the circle and an arrow of the same length points right from "
       "its right side. In the second, the charge moves to the right at 0.9 c; the lines bunch toward the "
       "vertical, leaving wide gaps to the left and right. The arrow up from the top of the circle is 2.29 times "
       "as long, and the arrow to the right is a stub, 0.19 times as long.")


def panel(c, g: float, beta: float):
    c.view(-1.05, 1.75, -1.05, 1.62)
    for k in range(16):
        a = turned(math.radians(22.5 * k), g)
        c.path([(R0 * math.cos(a), R0 * math.sin(a)), (R * math.cos(a), R * math.sin(a))], color="ink",
               width=style.VECTOR)
    c.circle((0.0, 0.0), R, color="ink", width=style.CTRL, dash="dashed")
    ph.particle(c, (0.0, 0.0))
    up = L0 * size(math.pi / 2, beta)
    side = L0 * size(0.0, beta)
    c.arrow((0.0, R), (0.0, R + up), color="accent", width=style.CURVE)
    c.arrow((R, 0.0), (R + side, 0.0), color="accent", width=style.CURVE)
    return up, side


@figure("r1-11-pancake", size=(FULL, 2.3), panels=2, alt=ALT)
def pancake(a, b):
    up, side = panel(a, 1.0, 0.0)
    a.label((0.0, R + up), "E_0", pos="above", gap=3, color="accent")
    a.label((R + side, 0.0), "E_0", pos="right", gap=3, color="accent")
    a.caption = "at rest"
    up, side = panel(b, G, BETA)
    b.label((0.0, R + up), "2.29E_0", pos="above", gap=3, color="accent")
    b.label((R + side, 0.0), "0.19E_0", pos="right", gap=3, color="accent")
    b.arrow((-0.25, -0.98), (0.25, -0.98), color="ink", width=style.VECTOR, label="0.9c", pos="right")
    b.caption = "at $0.9c$"
