"""S15, Chapter 13, fig:flu-column (the derivation of eq:flu-depth). An open tank of water, and in it a column of the
water itself, marked by a dashed outline: its top is the surface, its bottom is at the depth h, and its cross
section has the area A. Three forces act on the column along the vertical: the push of the air p_0 A down on its
top, its weight rho A h g down, and the push of the water below, p A, up on its bottom. Short equal
arrows at the sides mark the side pushes, which cancel. The lengths of the arrows are in the drawing only; the up
arrow is as long as the two down arrows together.
"""

from _s15_13a import tank, water

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = 0.0, 1.95            # the tank
FLOOR, TOP, SURF = -0.1, 1.55, 1.3
CX, CW = 0.75, 0.8            # the middle and the width of the column
BOT = 0.6                     # the bottom of the column
L_AIR, L_W = 0.32, 0.26       # the arrows down
L_UP = L_AIR + L_W

ALT = ("An open tank of water seen from the side. A column of the water is marked with a dashed outline, from the "
       "surface down to its bottom, with the words area A near its top. A dimension line beside it marks its "
       "depth h. An arrow from above the surface points down onto the top of the column, labelled p_0 A. An arrow "
       "points down from the middle of the column, labelled rho A h g. A longer arrow points up onto "
       "the bottom of the column from below, labelled p A. Two short equal arrows push in on the two sides of the "
       "column.")


@figure("s15-13-column", size=(2.6, 2.3), alt=ALT)
def picture(c):
    water(c, X0, X1, FLOOR, SURF)
    tank(c, X0, X1, FLOOR, TOP)
    xl, xr = CX - CW / 2, CX + CW / 2
    c.path([(xl, SURF), (xl, BOT), (xr, BOT), (xr, SURF)], color="ink", width=style.VECTOR, dash="dashed",
           closed=True)
    c.text((CX, SURF - 0.05), "area $A$", pos="below")
    ph.force(c, (CX, SURF + L_AIR), (0.0, -L_AIR), r"p_0 A", color="ink", at=0.35, pos="right")
    mid = (BOT + SURF) / 2 - 0.05
    ph.force(c, (CX + 0.14, mid + 0.12), (0.0, -L_W), r"\rho A h g", color="ink", at=0.5, pos="left")
    ph.force(c, (CX, BOT - L_UP), (0.0, L_UP), r"p A", color="ink", at=0.4, pos="right")
    for x, s in ((xl, 1), (xr, -1)):
        c.arrow((x - s * 0.17, BOT + 0.12), (x, BOT + 0.12), color="ink", width=style.VECTOR)
    ph.dimension(c, (xr + 0.3, BOT), (xr + 0.3, SURF), r"h", offset=0.0)
    c.helper((xr + 0.02, BOT), (xr + 0.36, BOT))
