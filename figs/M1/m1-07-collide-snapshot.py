"""M1, Chapter 7, fig:collide-snapshot. 30 equal smooth hard discs in a square box whose edges wrap around, from the
event-driven simulation collide_discs of _m1_07.py: radius 0.04 of the side L of the box (the discs cover 15 percent of
the area), all with the speed v0 in random directions (seed 6), elastic (e = 1). (a) The start, (b) after 200
collisions. The velocity arrows have the length 0.1 L for the speed v0. A disc or an arrow that crosses an edge is also
drawn where it comes back in at the other edge, and the drawing is cut at the box."""

import math

from _m1_07 import collide_discs

from phb.figlib import FULL, figure, style, tint

N, RAD, NCOLL, SEED = 30, 0.04, 200, 6
RUN = collide_discs(N, RAD, 1.0, NCOLL, SEED)
SP0 = [math.hypot(*v) for v in RUN["v0"]]
SP = [math.hypot(*v) for v in RUN["v"]]
assert 0.1 < N * math.pi * RAD ** 2 < 0.2                                  # the area fraction
assert max(SP0) - min(SP0) < 1e-12 and abs(SP0[0] - 1.0) < 1e-12            # one speed at the start
assert min(SP) < 0.2 and max(SP) > 2.0                                      # a wide spread after 200 collisions
assert abs(sum(s * s for s in SP) - sum(s * s for s in SP0)) < 1e-9         # the same kinetic energy

ALT = ("Two square boxes, each with 30 small discs and an arrow on each disc for its velocity. (a) At the start all "
       "arrows have the same length and point in random directions. (b) After 200 elastic collisions the arrows "
       "have many different lengths. The fastest disc moves at about 2.2 times the first speed, and the slowest at "
       "less than 0.1 times it.")

K = 0.1      # the length of the arrow for the speed 1, in units of the side of the box


def panel(c, x, v):
    c.view(-0.004, 1.004, -0.004, 1.004)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
    shapes = []
    for (px, py), (ux, uy) in zip(x, v, strict=True):
        for sx in (-1, 0, 1):
            for sy in (-1, 0, 1):
                p, q = (px + sx, py + sy), (px + sx + K * ux, py + sy + K * uy)
                lo = (min(p[0] - RAD, q[0]), min(p[1] - RAD, q[1]))
                hi = (max(p[0] + RAD, q[0]), max(p[1] + RAD, q[1]))
                if lo[0] < 1 and hi[0] > 0 and lo[1] < 1 and hi[1] > 0:     # this copy shows in the box
                    shapes.append((p, q))
    for p, _ in shapes:
        c.circle(p, RAD, color="ink", width=style.CTRL, fill=tint("muted", 0.75))
    for p, q in shapes:
        if math.hypot(q[0] - p[0], q[1] - p[1]) > 0.5 * RAD:
            c.arrow(p, q, color="accent", width=style.VECTOR)


@figure("m1-07-collide-snapshot", size=(FULL, 2.9), panels=2, alt=ALT)
def snapshot(a, b):
    panel(a, RUN["x0"], RUN["v0"])
    a.caption = "start"
    panel(b, RUN["x"], RUN["v"])
    b.caption = "after 200 collisions"
