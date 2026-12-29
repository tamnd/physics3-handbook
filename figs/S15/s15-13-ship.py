"""S15, Chapter 13, fig:flu-ship (floating and sinking). (a) A block of steel sinks through the water: its weight F_g
is much larger than the buoyant force F_B. The arrows are in proportion: steel is 7.8 times as dense
as water (_s15_13a.RHO_STEEL), so F_B is 1/7.8 of F_g for the block fully under. (b) The same steel shaped as a hull
floats, with air inside: F_B equals F_g. The hull is seen in cut, a thin wall round the air.
"""

from _s15_13a import RHO_STEEL, RHO_W, tank, water

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = -0.75, 0.75          # the tank
FLOOR, SURF = 0.0, 1.3
LG = 0.85                     # the length of F_g
LB_BLOCK = LG * RHO_W / RHO_STEEL
assert f"{LG / LB_BLOCK:.1f}" == "7.8"

ALT = ("Two panels, each with a tank of water. (a) A small grey block of steel in the middle of the water, with a "
       "long arrow down from it, labelled F_g, and a short arrow up, labelled F_B. (b) A hull seen in "
       "cut, a thin wall shaped like a wide U with air inside, floats at the surface. An arrow down "
       "from it, labelled F_g, and an arrow of the same length up, labelled F_B.")


def scene(c):
    water(c, X0, X1, FLOOR, SURF)
    tank(c, X0, X1, FLOOR, SURF + 0.98)
    c.view(X0 - 0.05, X1 + 0.05, FLOOR - 0.05, SURF + 1.03)


def block(a):
    scene(a)
    yc = 1.02
    ph.block(a, (0.0, yc), 0.24, 0.2, fill="muted", k=0.45)
    ph.force(a, (0.0, yc - 0.1), (0.0, -LG), r"F_g", color="ink", at=1.0, pos="right")
    ph.force(a, (0.0, yc + 0.1), (0.0, LB_BLOCK), r"F_B", color="ink", at=1.0, pos="right")


def hull(b):
    scene(b)
    x0, x1, y0, y1 = -0.5, 0.5, SURF - 0.22, SURF + 0.16
    outer = [(x0, y1), (x0 + 0.08, y0), (x1 - 0.08, y0), (x1, y1)]
    b.path(outer, color=None, closed=True, fill="white")
    b.path(outer, color="ink", width=2.0)
    yc = SURF - 0.03
    ph.force(b, (0.12, yc), (0.0, -LG), r"F_g", color="ink", at=1.0, pos="right")
    ph.force(b, (-0.12, yc), (0.0, LG), r"F_B", color="ink", at=1.0, pos="right")


@figure("s15-13-ship", size=(4.2, 2.0), panels=2, alt=ALT)
def picture(a, b):
    a.caption = "a block of steel"
    b.caption = "the same steel as a hull"
    block(a)
    hull(b)
