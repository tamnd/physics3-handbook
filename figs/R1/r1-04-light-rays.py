"""R1, Chapter 4, fig:lrt-light-rays and eq:lrt-light-rays. A boost of 0.6c acting on events in the plane of ct and x.

(a) The origin O, the event A = (ct, x) = (1, 1) on the forward light ray, the event B = (1, -1) on the backward ray,
and the square O, A, A + B, B that they span (side sqrt 2, area 2).
(b) The same events in the moving frame (boost of _r1_04): A goes to 0.5 A and B to 2 B, so the square becomes a
rectangle of sides 0.5 sqrt 2 and 2 sqrt 2 along the light rays, with the same area 2 (eq:lrt-det). One scale for
both panels; the light rays are dashed.
"""

from _r1_04 import BETA, boost

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A0, B0 = (1.0, 1.0), (1.0, -1.0)  # (ct, x)
A1, B1 = boost(BETA, *A0), boost(BETA, *B0)
assert max(abs(A1[0] - 0.5), abs(A1[1] - 0.5), abs(B1[0] - 2.0), abs(B1[1] + 2.0)) < 1e-12


def area(p, q):
    return abs(p[0] * q[1] - p[1] * q[0])


assert abs(area(A0, B0) - area(A1, B1)) < 1e-12 and abs(area(A0, B0) - 2.0) < 1e-12

ALT = ("Two graphs side by side, with x across and c t up, and the two light rays from the origin dashed: x equal to "
       "c t going up to the right and x equal to minus c t going up to the left. In the first, event A is on the "
       "forward ray at c t equal to 1 and x equal to 1, and event B on the backward ray at c t equal to 1 and x "
       "equal to minus 1. With the origin they span a shaded square. In the second, after a boost of 0.6 c, A has "
       "moved down its ray to half its distance from the origin, at 0.5 and 0.5, and B has moved up its ray to twice "
       "its distance, at c t equal to 2 and x equal to minus 2. The square has become a long thin shaded rectangle "
       "along the light rays, with the same area.")


def panel(c, a, b):
    f = ph.Frame(c, (-2.4, 1.4), (0, 2.8), box=(0, 0, 2.3, 1.7))
    f.axes("x", "ct", "", "", xticks=[-2, -1, 0, 1], yticks=[0, 1, 2], yat=0.0)
    c.path([f(0, 0), f(1.4, 1.4)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([f(0, 0), f(-2.4, 2.4)], color="muted", width=style.CONSTR, dash="dashed")
    s = (a[0] + b[0], a[1] + b[1])
    c.region([f(0, 0), f(a[1], a[0]), f(s[1], s[0]), f(b[1], b[0])], color="accent", edge="accent")
    for p, name, pos in ((a, r"A", "right"), (b, r"B", "left")):
        f.point(p[1], p[0], color="accent", r=2.4)
        c.label(f(p[1], p[0]), name, pos=pos, gap=4)
    return f


@figure("r1-04-light-rays", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def light_rays(a, b):
    panel(a, A0, B0)
    a.caption = "before the boost"
    panel(b, A1, B1)
    b.caption = "after the boost"
