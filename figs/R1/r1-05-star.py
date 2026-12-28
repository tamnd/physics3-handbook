"""R1, Chapter 5, fig:std-star and ex:std-star. The ship and the star on the diagram of the Earth, in years and light
years.

The departure O at the origin; the star at rest at x = 5; the explosion E = (5, 3). The world line of the ship,
x = 0.8 ct (its ct' axis), and its x' axis ct = 0.8 x, which passes x = 5 at ct = 4 (open dot), above E. The dashed
line ct = 0.6 x through O and E is the x' axis of the frame at 0.6c (B_ONCE of _r1_05). The ray of light from O,
x = ct, reaches the star at ct = 5, after E.
"""

from _r1_05 import B_ONCE, B_SHIP, CT_E, X_STAR, axes_st, light, ticks_st

from phb.figlib import FULL, figure, style

R = 6.4
assert B_SHIP * X_STAR == 4.0 and B_ONCE * X_STAR == CT_E

ALT = ("A spacetime diagram of the frame of the Earth, with x across from 0 to 6 light years and c t up from 0 to 6 "
       "years. The star rests at x equal to 5, and a dot E on its world line at c t equal to 3 marks the explosion. "
       "The world line of the ship leaves the origin O and leans to the right. Three lines leave O to the right: "
       "the x prime axis of the ship, which rises with the slope 0.8 and passes above E at an open dot at c t equal "
       "to 4, labelled now for the ship; a dashed line through E, labelled now at 0.6 c; and a grey dashed ray of "
       "light, which reaches the star at a grey dot at c t equal to 5.")


@figure("r1-05-star", size=(FULL, 3.2), alt=ALT)
def star(c):
    c.view(-1.0, 9.9, -0.9, 6.9)
    axes_st(c, -0.8, R, -0.7, 6.3)
    ticks_st(c, xs=(1, 2, 3, 4, 5, 6), ys=(1, 2, 3, 4, 5, 6))
    c.path([(X_STAR, 0.0), (X_STAR, 6.3)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (X_STAR, X_STAR / B_SHIP)], color="accent", width=style.CURVE)
    c.path([(-0.8, -0.8 * B_SHIP), (R, R * B_SHIP)], color="accent", width=style.CURVE)
    c.path([(-0.8, -0.8 * B_ONCE), (R, R * B_ONCE)], color="ink", width=style.CTRL, dash="dashed")
    light(c, (0.0, 0.0), (6.2, 6.2))
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.label((0.0, 0.0), "O", pos="below left", gap=4)
    c.point((X_STAR, CT_E), color="ink", r=2.4)
    c.label((X_STAR, CT_E), "E", pos="below right", gap=4)
    c.point((X_STAR, B_SHIP * X_STAR), color="accent", r=2.0, hollow=True)
    c.point((X_STAR, X_STAR), color="muted", r=2.0)
    c.text((X_STAR, 1.5), "star", pos="right", gap=4)
    c.text((B_SHIP * 4.0, 4.0), "ship", pos="left", color="accent", gap=5)
    c.text((R, R * B_SHIP), "now for the ship", pos="right", color="accent", gap=4)
    c.text((R, R * B_ONCE), "now at $0.6c$", pos="right", gap=4)
    c.text((6.2, 6.2), "light", pos="right", gap=3)
