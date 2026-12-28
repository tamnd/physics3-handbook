"""R1, Chapter 5, fig:std-opening. The ship and the star on the diagram of the Earth, in years and light years.

The Earth rests at x = 0 and the star at x = 5. The ship leaves the Earth at the event O at 0.8c, so its world line is
x = 0.8 ct, up to the star at ct = 6.25. The star explodes at E = (5, 3) (B_SHIP, X_STAR, CT_E of _r1_05), and the
light of the explosion runs back to the Earth along x = 5 - (ct - 3), which reaches x = 0 at ct = 8. The dashed line
ct = 0.8 x through O is the x' axis of the ship, the events at its time zero; E lies below it.
"""

from _r1_05 import B_SHIP, CT_E, X_STAR, axes_st, light, ticks_st

from phb.figlib import FULL, figure, style

CT_BACK = CT_E + X_STAR
assert CT_BACK == 8.0 and B_SHIP * X_STAR > CT_E

ALT = ("A spacetime diagram of the frame of the Earth, with x across from 0 to 6 light years and c t up from 0 to 8 "
       "years. The world line of the Earth runs up the time axis, and the world line of the star runs straight up "
       "at x equal to 5. The world line of the ship leaves the origin O and leans to the right, reaching the star "
       "at c t equal to 6.25. A dot E on the world line of the star at c t equal to 3 marks the explosion. A grey "
       "dashed ray of light runs from E up and to the left and reaches the Earth at c t equal to 8. A dashed line "
       "through O rises to the right with the slope 0.8. It passes above E and is labelled now for the ship.")


@figure("r1-05-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    c.view(-1.6, 9.9, -0.9, 9.0)
    axes_st(c, -0.6, 6.4, -0.6, 8.6)
    ticks_st(c, xs=(1, 2, 3, 4, 5, 6), ys=(1, 2, 3, 4, 5, 6, 7, 8))
    c.path([(0.0, 0.0), (0.0, 8.6)], color="ink", width=style.CURVE)
    c.path([(X_STAR, 0.0), (X_STAR, 8.6)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (X_STAR, X_STAR / B_SHIP)], color="accent", width=style.CURVE)
    light(c, (X_STAR, CT_E), (0.0, CT_BACK))
    c.path([(-0.6, -0.6 * B_SHIP), (6.4, 6.4 * B_SHIP)], color="accent", width=style.CTRL, dash="dashed")
    c.point((0.0, 0.0), color="accent", r=2.2)
    c.label((0.0, 0.0), "O", pos="below left", gap=4)
    c.point((X_STAR, CT_E), color="accent", r=2.4)
    c.label((X_STAR, CT_E), "E", pos="right", gap=4)
    c.point((0.0, CT_BACK), color="ink", r=2.2)
    c.text((0.0, 6.6), "Earth", pos="right", gap=4)
    c.text((X_STAR, 7.5), "star", pos="right", gap=4)
    c.text((X_STAR * 0.55, X_STAR * 0.55 / B_SHIP), "ship", pos="left", color="accent", gap=5)
    c.text((2.5, 5.5), "light", pos="above right", gap=3)
    c.text((6.4, 6.4 * B_SHIP), "now for the ship", pos="right", color="accent", gap=4)
