"""S15, Chapter 4, fig:cen-opening (the opening). The coaster of _s15_04a.py (CO_KNOTS), drawn to scale from the
side, S units of the drawing for each metre: the ground (the level of zero) hatched below, the track in the accent
colour, a cart at the top of the first hill, and the heights of the three hills, 40 m, 25 m and 18 m, as double
arrows from the ground (the third beside the hill, with thin lines from the ground and the top). Words name the chain lift and the brakes.
"""

from _s15_04a import CO_H1, CO_H2, CO_H3, track_points

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 5.0 / 140.0   # drawing units for each metre

ALT = ("The track of a roller coaster seen from the side above hatched ground marked level of zero. From a level "
       "start on the left, the track climbs a long slope marked chain lift to the highest hill, where a small cart "
       "stands at the top. It drops to the ground, rises over a lower second hill, drops again, rises over a still "
       "lower third hill and ends on a level run marked brakes. Double arrows from the ground to the tops of the "
       "hills are marked 40 m, 25 m and 18 m.")


@figure("s15-04-opening", size=(5.2, 1.9), alt=ALT)
def opening(c):
    ph.ground(c, -0.1, 5.1, 0.0)
    c.path(track_points(s=S), color="accent", width=style.CURVE)
    ph.cart(c, (36 * S, CO_H1 * S), w=0.3, h=0.1, color="accent")
    for x, h in ((36.0, CO_H1), (78.0, CO_H2)):
        ph.dimension(c, (x * S, 0.0), (x * S, h * S - 0.03), rf"{h:.0f}\,\mathrm{{m}}", offset=0.0)
    ph.dimension(c, (110 * S, 0.0), (110 * S, CO_H3 * S), rf"{CO_H3:.0f}\,\mathrm{{m}}", offset=-0.36)
    c.text((19 * S, 22 * S), "chain lift", pos="left")
    c.text((137 * S, 0.06), "brakes", pos="above")
    c.text((5.1, -0.2), "level of zero", pos="left")
