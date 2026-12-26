"""S15, Chapter 7, fig:mom-swap (sec:mom-elastic): two equal carts in an elastic collision, the positive direction
to the right. (a) Before: cart 1 moves at v_1, cart 2 is at rest. (b) After: cart 1 is at rest, and cart 2 moves at
v_2' = v_1. The velocity is an open arrow of the same length in both panels (0.60 m/s at 1.0 unit for each m/s).
"""

from _s15_06a import positive
from _s15_07a import trolley
from _s15_07b import SW_M, SW_V, elastic, velocity

from phb.figlib import figure

KV = 1.0
YT, YV = 0.0, 0.42
X1, X2 = 0.5, 1.75
assert elastic(SW_M, SW_M, SW_V) == (0.0, SW_V)

ALT = ("Two panels, each with two carts of the same size on a level track. A thin arrow, marked positive, points to "
       "the right. (a) Before: cart 1, marked m, moves to the right with an open arrow v 1 toward cart 2, marked m, "
       "which is at rest, v 2 = 0. (b) After: cart 1 is at rest, v 1 prime = 0, and cart 2 moves to the right with "
       "an open arrow v 2 prime = v 1 of the same length as the arrow in (a).")


def panel(c, v1, v2, l1, l2):
    c.path([(-0.05, YT), (2.3, YT)], color="ink", width=0.6)
    for x, v, lab in ((X1, v1, l1), (X2, v2, l2)):
        trolley(c, x, YT, w=0.6, h=0.2, label="m")
        if v == 0:
            c.label((x, YV - 0.06), lab, pos="above", gap=0)
        else:
            velocity(c, x - KV * v / 2, YV, v, KV, lab)


@figure("s15-07-swap", size=(4.2, 1.0), panels=2, ratios=(1.0, 1.0), alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    panel(a, SW_V, 0.0, "v_1", "v_2 = 0")
    panel(b, 0.0, SW_V, "v_1' = 0", "v_2' = v_1")
    positive(a, (0.95, YV), 0.35)
