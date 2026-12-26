"""S15, Chapter 7, fig:mom-triangle (ex:mom-pool): for equal masses the momentum law reads v1 = v1' + v2', so the
three velocities, tip to tail, make a triangle: v1' (1.73 m/s at 30 degrees) and then v2' (1.0 m/s at -60 degrees)
end at the tip of v1 (2.0 m/s along x). The angle between v1' and v2' is 90 degrees, and 3.0 + 1.0 = 4.0 in m^2/s^2 is
the theorem of Pythagoras, the statement that the kinetic energy is the same.
"""

import numpy as np

from _s15_03a import open_arrow
from _s15_07d import P1X, P1Y, PV1

from phb.figlib import figure

K = 1.0                                   # units for each m/s
O = np.array([0.0, 0.0])
A = np.array([K * PV1, 0.0])
B = np.array([K * P1X, K * P1Y])
assert abs((B - O) @ (A - B)) < 1e-12     # the right angle at B

ALT = ("A triangle of three open arrows. The arrow v 1 runs from a point along the bottom to the right. The arrow v 1 "
       "prime runs from the same point up and to the right, at 30 degrees, and from its tip the arrow v 2 prime runs "
       "down and to the right to the tip of v 1. A square mark shows a right angle between v 1 prime and v 2 prime.")


@figure("s15-07-triangle", size=(3.64, 1.5), alt=ALT)
def fig(c):
    open_arrow(c, O, A, w=0.03, head=0.12)
    open_arrow(c, O, B, w=0.03, head=0.12)
    open_arrow(c, B, A, w=0.03, head=0.12)
    c.label(A / 2 - (0.0, 0.05), r"\mathbf{v}_1", pos="below", gap=3)
    c.label((O + B) / 2, r"\mathbf{v}_1'", pos="above left", gap=4)
    c.label((B + A) / 2, r"\mathbf{v}_2'", pos="above right", gap=4)
    c.right_angle(B, O, A, s=7)
    c.angle(O, A, B, label=r"30^\circ", r=24)
