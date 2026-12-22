"""F3, Chapter 11, fig:eig-carts. Two carts of mass m between two walls, joined by three springs of constant k.

The walls are 7.8 apart (units of the drawing); the carts, 1.2 wide, rest with their centres at 2.4 and 5.4, so that
the three springs are each 1.8 long at rest (asserted). The middle spring is in the accent. Short ticks under the carts
mark the rest places, and arrows from them give the shifts x1 and x2, positive to the right.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WALLS, REST, W, H, R = (0.0, 7.8), (2.4, 5.4), 1.2, 0.5, 0.1
GAPS = (REST[0] - W / 2 - WALLS[0], REST[1] - REST[0] - W, WALLS[1] - REST[1] - W / 2)
assert all(abs(g - 1.8) < 1e-12 for g in GAPS)

ALT = ("Two carts, each labelled m, on a level track between two walls. A spring k joins the left wall to the left "
       "cart, a spring k in the accent colour joins the two carts, and a spring k joins the right cart to the right "
       "wall. Under each cart an arrow pointing right from its rest place is labelled x1 and x2.")


@figure("f3-11-carts", size=(FULL, 1.45), alt=ALT)
def carts(c):
    ph.ground(c, WALLS[0], WALLS[1], 0.0)
    ph.wall(c, WALLS[0], 0.0, 1.1)
    ph.wall(c, WALLS[1], 0.0, 1.1, side="right")
    hy = 1.5 * R + H / 2
    ph.spring(c, (WALLS[0], hy), (REST[0] - W / 2, hy), coils=6, width=0.2, label="k")
    ph.spring(c, (REST[0] + W / 2, hy), (REST[1] - W / 2, hy), coils=6, width=0.2, label="k", color="accent")
    ph.spring(c, (REST[1] + W / 2, hy), (WALLS[1], hy), coils=6, width=0.2, label="k")
    for i, x in enumerate(REST):
        ph.cart(c, (x, 0), w=W, h=H, r=R, color="muted", label="m")
        c.path([(x, -0.12), (x, -0.32)], color="ink", width=style.AXIS)
        c.arrow((x, -0.22), (x + 0.8, -0.22), color="ink", width=style.VECTOR, label=f"x_{i + 1}", pos="right")
