"""S15, Chapter 7, fig:mom-restitution (sec:mom-restitution, eq:mom-restitution): the speeds that define the
coefficient of restitution e. (a) Two equal carts on a track, before (top row) and after (bottom row) a collision
with e = 0.5, the positive direction to the right: v_1 = 2.0 and v_2 = 0.8 m/s approach at 1.2 m/s, and v_1' = 1.1
and v_2' = 1.7 m/s separate at 0.6 m/s. (b) A ball and the floor, the positive direction up: the ball comes down at
2.0 m/s and leaves at 1.5 m/s (e = 0.75). No numbers are printed; the arrows are 0.3 units long for each m/s.
"""

from _s15_03a import open_arrow
from _s15_06a import positive
from _s15_07a import trolley
from _s15_07b import velocity

from phb.figlib import figure, style
from phb.figlib import physics as ph

RS_E, RS_V1, RS_V2 = 0.5, 2.0, 0.8         # (a): equal carts
RS_U1 = ((1 - RS_E) * RS_V1 + (1 + RS_E) * RS_V2) / 2
RS_U2 = ((1 + RS_E) * RS_V1 + (1 - RS_E) * RS_V2) / 2
assert abs(RS_U1 + RS_U2 - (RS_V1 + RS_V2)) < 1e-12                       # momentum, equal masses
assert abs((RS_U2 - RS_U1) - RS_E * (RS_V1 - RS_V2)) < 1e-12              # eq:mom-restitution
assert RS_U1 ** 2 + RS_U2 ** 2 < RS_V1 ** 2 + RS_V2 ** 2                  # kinetic energy is lost
BL_E, BL_V = 0.75, 2.0                      # (b): the ball

KV = 0.3
YA, YB, DV = 0.0, 0.85, 0.42
W, H = 0.55, 0.18
R = 0.13

ALT = ("Two panels. (a) Two carts on a track, drawn twice. In the top row, before the collision, cart m 1 moves to "
       "the right with a long open arrow v 1, toward cart m 2, which moves to the right with a short open arrow v 2. "
       "A thin arrow, marked positive, points to the right. In the bottom row, after the collision, cart m 1 moves "
       "to the right with an open arrow v 1 prime, and cart m 2 moves to the right with a longer open arrow v 2 "
       "prime. (b) A ball above a hatched floor, drawn twice. A thin arrow, marked positive, points up. On the left, "
       "the ball moves down with an open arrow v 1. On the right, the ball moves up with a shorter open arrow v 1 "
       "prime.")


@figure("s15-07-restitution", size=(4.6, 1.7), panels=2, ratios=(1.35, 1.0), alt=ALT)
def fig(a, b):
    a.caption = "two carts"
    b.caption = "a ball on the floor"
    for y, (x1, x2), (v1, v2), (l1, l2) in ((YB, (0.4, 1.9), (RS_V1, RS_V2), ("v_1", "v_2")),
                                            (YA, (0.75, 2.0), (RS_U1, RS_U2), ("v_1'", "v_2'"))):
        a.path([(-0.05, y), (2.45, y)], color="ink", width=0.6)
        trolley(a, x1, y, w=W, h=H, label="m_1")
        trolley(a, x2, y, w=W, h=H, label="m_2")
        velocity(a, x1 - KV * v1 / 2, y + DV, v1, KV, l1)
        velocity(a, x2 - KV * v2 / 2, y + DV, v2, KV, l2)
    positive(a, (1.0, YB + DV), 0.35)

    ph.ground(b, -0.1, 1.65, 0.0)
    ph.ball(b, (0.3, 0.5), R)
    open_arrow(b, (0.58, 0.5 + KV * BL_V / 2), (0.58, 0.5 - KV * BL_V / 2))
    b.label((0.62, 0.5), "v_1", pos="right", gap=2)
    ph.ball(b, (1.1, 0.5), R)
    open_arrow(b, (1.38, 0.5 - KV * BL_E * BL_V / 2), (1.38, 0.5 + KV * BL_E * BL_V / 2))
    b.label((1.42, 0.5), "v_1'", pos="right", gap=2)
    b.path([(-0.2, 0.32), (-0.2, 0.72)], color="ink", width=style.AXIS, arrow="->")
    b.text((-0.2, 0.72), "positive", pos="above", gap=3)
