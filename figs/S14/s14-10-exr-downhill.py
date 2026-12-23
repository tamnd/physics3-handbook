"""S14, Chapter 10, fig:frc-exr-downhill (exr:frc-downhill, made up). A straight hill that drops to the right,
1.0 m for each 10 m along the level (HL_H, HL_D of _s14_10c), drawn to scale in metres. A car on it faces down the
hill, and an open arrow ahead of its roof shows that it moves down the hill. Under the road a triangle of grey lines
shows the drop: an upright side of 1.0 m and a level side of 10 m, with the road as the third side. No forces: the
problem asks for them.
"""

import math

from _s14_02a import open_arrow
from _s14_10c import HL_D, HL_H, car_on

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (HL_H, HL_D) == (1.0, 10.0)

K = HL_H / HL_D                # the drop for each metre along the level
X0, X1, Y0 = -0.6, 12.6, -0.9  # the ends of the road and the bottom of the ground
TOP = 1.45                     # the height of the road at x = 0
A = 1.6                        # the level distance of the upper corner of the triangle


def y(x):
    return TOP - K * x


ALT = ("A side view of a straight road that drops to the right, with the ground under it shaded. A car on the road "
       "faces down the hill, to the right. An open arrow ahead of its roof points down along the road, marked "
       "velocity. Under the road a triangle of grey lines lies in the ground: an upright side marked 1.0 m, and a "
       "level side marked 10 m that ends on the road. The road itself is the long side of the triangle.")


@figure("s14-10-exr-downhill", size=(5.0, 1.6), alt=ALT)
def downhill(c):
    c.path([(X0, y(X0)), (X1, y(X1)), (X1, Y0), (X0, Y0)], color=None, closed=True, fill="muted!15")
    c.path([(X0, y(X0)), (X1, y(X1))], color="ink", width=style.VECTOR)
    t = math.degrees(math.atan(K))
    s = ph.Slope((X1, y(X1)), t, (X1 - X0) / math.cos(math.radians(t)), -1)
    along = (X1 - 3.8) / math.cos(math.radians(t))
    car_on(c, s, along, facing=-1)
    p = s.at(along - 2.6, 1.3)
    q = s.at(along - 5.4, 1.3)
    open_arrow(c, p, q, w=0.12, head=0.6)
    c.text(tuple((p + q) / 2 + 0.25 * s.n), "velocity", pos="above", gap=2)
    # the triangle: down from the road at x = A, then level to the road
    b = A + HL_D
    c.helper((A, y(A)), (A, y(b)))
    c.helper((A, y(b)), (b, y(b)))
    c.right_angle((A, y(b)), (b, y(b)), (A, y(A)), s=5)
    c.text((A, (y(A) + y(b)) / 2), "1.0 m", pos="left", gap=4)
    c.text(((A + b) / 2, y(b)), "10 m", pos="below", gap=3)
