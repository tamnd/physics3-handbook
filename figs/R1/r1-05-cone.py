"""R1, Chapter 5, fig:std-cone. The light cone of the event O.

(a) Two directions of space, x and y, drawn in a simple oblique view, and ct up. The light of a flash at O fills the
upper cone, c^2t^2 = x^2 + y^2 with t > 0, and the light that arrives at O fills the lower one. The rims are drawn as
ellipses, the circles ct = +-H seen from a little above. The inside of the upper cone is the future of O, the inside
of the lower cone its past, and the outside of both its elsewhere.
(b) One direction of space, in metres: the cone is the V of the rays x = +-ct and its mirror image. A = (1, 2) has
s^2 = 4 - 1 = 3 > 0 and ct > 0, in the future; B = (2, 1) has s^2 = 1 - 4 = -3 < 0, in the elsewhere.
"""

import math

from _r1_05 import axes_st, light

from phb.figlib import FULL, figure, style

H = 1.6          # the height of the rims in (a)
K = 0.28         # the flattening of the rims in the oblique view
A, B = (1.0, 2.0), (2.0, 1.0)
assert A[1] ** 2 - A[0] ** 2 == 3 and B[1] ** 2 - B[0] ** 2 == -3

ALT = ("Two drawings side by side. The first shows a double cone with its tip at the event O, drawn in perspective, "
       "with c t up and two axes of space, x and y, across. The upper cone opens upward to a rim at the top and is "
       "shaded and labelled future; the lower cone opens downward and is shaded and labelled past; the space "
       "outside both is labelled elsewhere. The second shows the same with one axis of space, in metres: two grey "
       "dashed rays cross at O, the region above O between them is shaded and labelled future, the region below "
       "is labelled past, and the regions at the sides are labelled elsewhere. A dot A at x equal to 1 and c t equal "
       "to 2 lies in the future, and a dot B at x equal to 2 and c t equal to 1 lies in the elsewhere.")


def rim(sign: float, n: int = 90):
    """The points of the rim ct = sign H, an ellipse of half axes H and K H."""
    return [(H * math.cos(2 * math.pi * i / n), sign * H + K * H * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


@figure("r1-05-cone", size=(FULL, 2.8), panels=2, alt=ALT)
def cone(a, b):
    a.view(-2.3, 2.3, -2.3, 2.45)
    for sign in (1.0, -1.0):
        front = [(H * math.cos(t), sign * H - K * H * math.sin(t))
                 for t in [math.pi * i / 60 for i in range(61)]]
        a.region([(0.0, 0.0)] + front, color="accent")
        a.path(rim(sign), color="accent", width=style.CURVE)
        a.path([(-H, sign * H), (0.0, 0.0), (H, sign * H)], color="accent", width=style.CURVE)
    a.path([(0.0, -2.1), (0.0, 2.15)], color="ink", width=style.AXIS, arrow="->")
    a.path([(-2.0, 0.0), (2.0, 0.0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0.75, 0.5), (-0.95, -0.63)], color="ink", width=style.AXIS, arrow="->")
    a.label((0.0, 2.15), "ct", pos="right", gap=4)
    a.label((2.0, 0.0), "x", pos="right", gap=3)
    a.label((-0.95, -0.63), "y", pos="below left", gap=2)
    a.point((0.0, 0.0), color="ink", r=2.0)
    a.label((0.0, 0.0), "O", pos="right", gap=5)
    a.text((0.0, 1.05), "future", pos="right", gap=4)
    a.text((0.0, -1.05), "past", pos="right", gap=4)
    a.text((1.0, 0.45), "elsewhere", pos="right", gap=2)
    a.caption = "two directions of space"
    R = 2.3
    b.view(-2.9, 3.4, -2.75, 2.85)
    for s in (1.0, -1.0):
        b.region([(0.0, 0.0), (R, s * R), (-R, s * R)], color="accent")
    axes_st(b, -R, R, -R, R)
    light(b, (-R, -R), (R, R))
    light(b, (-R, R), (R, -R))
    for k in (1.0, 2.0):
        b.tick((k, 0.0), (0, 1))
        b.tick((0.0, k), (1, 0))
    b.label((1.0, 0.0), "1", pos="below", size="footnotesize", gap=2.6, tick=True)
    b.label((2.0, 0.0), "2", pos="below", size="footnotesize", gap=2.6, tick=True)
    b.point((0.0, 0.0), color="ink", r=2.0)
    b.label((0.0, 0.0), "O", pos="below left", gap=4)
    b.point(A, color="ink", r=2.2)
    b.label(A, "A", pos="right", gap=4)
    b.point(B, color="ink", r=2.2)
    b.label(B, "B", pos="right", gap=4)
    b.text((-0.6, 1.75), "future", pos="left", gap=0)
    b.text((-0.6, -1.75), "past", pos="left", gap=0)
    b.text((-2.0, 0.55), "elsewhere", pos="above", gap=2)
    b.caption = "one direction of space"
