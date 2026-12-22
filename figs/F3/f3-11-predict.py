"""F3, Chapter 11, fig:eig-predict. Two equal carts between two walls, started in three ways.

Three rows, A, B and C. Each row has two walls 6.0 apart (units of the drawing), three springs and two carts of width
1.0 whose rest centres are at 2.0 and 4.0. The starting shifts are (1, 1) cm in A, (-1, 1) cm in B and (1, 0) cm in C,
drawn at 0.4 units per centimetre: the rest place of a moved cart is a dashed outline, and an accent arrow above the
cart runs from the rest centre to the new centre. The springs are drawn between the walls and the carts at their
starting places, so their lengths show the stretch (asserted: the gap of the middle spring is 1.0 at rest and in A, 1.8 in B
and 0.6 in C).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

STARTS = {"A": (1.0, 1.0), "B": (-1.0, 1.0), "C": (1.0, 0.0)}
SCALE, W, H, R = 0.4, 1.0, 0.42, 0.09
REST = (2.0, 4.0)
WALL = (0.0, 6.0)


def middle(s):
    return (REST[1] + SCALE * s[1] - W / 2) - (REST[0] + SCALE * s[0] + W / 2)


assert abs(REST[1] - REST[0] - W - 1.0) < 1e-12
assert round(middle((0, 0)), 3) == 1.0 and round(middle(STARTS["B"]), 3) == 1.8
assert round(middle(STARTS["C"]), 3) == 0.6 and round(middle(STARTS["A"]), 3) == 1.0

ALT = ("Three rows, A, B and C, each with two carts between two walls, joined by three springs. In row A both carts "
       "are moved 1 centimetre to the right of their rest places, shown dashed. In row B the left cart is moved 1 "
       "centimetre to the left and the right cart 1 centimetre to the right, so the middle spring is stretched. In "
       "row C the left cart is moved 1 centimetre to the right and the right cart stays at its rest place, so the "
       "middle spring is squeezed.")


@figure("f3-11-predict", size=(FULL, 2.5), alt=ALT)
def predict(c):
    for row, key in enumerate("ABC"):
        y = -row * 1.3
        s = STARTS[key]
        ph.ground(c, WALL[0], WALL[1], y)
        ph.wall(c, WALL[0], y, y + 0.85)
        ph.wall(c, WALL[1], y, y + 0.85, side="right")
        xs = [REST[i] + SCALE * s[i] for i in range(2)]
        hy = y + 1.5 * R + H / 2
        ph.spring(c, (WALL[0], hy), (xs[0] - W / 2, hy), coils=5, width=0.16)
        ph.spring(c, (xs[0] + W / 2, hy), (xs[1] - W / 2, hy), coils=5, width=0.16)
        ph.spring(c, (xs[1] + W / 2, hy), (WALL[1], hy), coils=5, width=0.16)
        for i in range(2):
            if s[i] != 0:
                x0 = REST[i]
                c.path([(x0 - W / 2, y + 1.5 * R), (x0 + W / 2, y + 1.5 * R), (x0 + W / 2, y + 1.5 * R + H),
                        (x0 - W / 2, y + 1.5 * R + H)], color="muted", width=style.CTRL, dash="dashed", closed=True)
            ph.cart(c, (xs[i], y), w=W, h=H, r=R, color="muted")
            if s[i] != 0:
                top = y + 1.5 * R + H + 0.14
                c.arrow((REST[i], top), (xs[i], top), color="accent", width=style.VECTOR)
        c.label((WALL[0] - 0.35, y + 0.4), rf"\mathrm{{{key}}}", pos="left", gap=2)
