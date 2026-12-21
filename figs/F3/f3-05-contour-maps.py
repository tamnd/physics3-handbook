"""F3, Chapter 5, fig:grd-contour-maps. Two field maps: a round hill and the temperature of the room.

(a) The round hill of _f3_05.hill, h = 120 exp(-(x^2 + y^2)/400^2) m, as grey bands with contour lines every 20 m,
and the point P = (200 m, 300 m) of ex:grd-hill-slopes. (b) The room of fig:grd-opening (_f3_05.room) with an
isotherm every 1 C. In both maps darker grey is a larger value. The text reads the 60 m line at x = 145 m and the
40 m line at x = 293 m on the line y = 300 m (asserted).
"""

import math

from _f3_05 import H0, P_HILL, ROOM_BOX, W, hill, level_label, room, sample, shade

from phb.figlib import FULL, figure, style

HBOX = (-600.0, 600.0, -600.0, 600.0)
HLEVELS = [20, 40, 60, 80, 100]
HGRID = sample(hill, HBOX, 140)
RLEVELS = list(range(14, 27))
RGRID = sample(room, ROOM_BOX, 100)


def x_at(level, y):
    """The x > 0 where the contour line of the level crosses the line y."""
    return math.sqrt(W**2 * math.log(H0 / level) - y * y)


assert round(x_at(60, 300)) == 145 and round(x_at(40, 300)) == 293

ALT = ("Two maps side by side, shaded in grey, darker for a larger value. (a) A round hill: five circles round a "
       "dark top in the middle, every 20 metres of height, closest together about halfway up. A point P sits to "
       "the upper right of the top, between the circles of 40 and 60 metres. (b) The room of the opening figure: "
       "dark rings round the heater at the left wall, light rings round the window at the right wall, and lines "
       "of equal temperature one degree apart between them.")


@figure("f3-05-contour-maps", size=(FULL, 2.45), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def contour_maps(a, b):
    a.view(*HBOX)
    lines = shade(a, HGRID, HLEVELS)
    for lev in (20, 60, 100):
        level_label(a, lines[lev], rf"{lev}\,\mathrm{{m}}", (-600, -420))
    x0, x1, y0, y1 = HBOX
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CONSTR, closed=True)
    a.point(P_HILL, color="accent", r=2.2)
    a.label(P_HILL, r"\mathrm{P}", pos="above right", halo=True)
    a.caption = "a round hill"

    b.view(*ROOM_BOX)
    rl = shade(b, RGRID, RLEVELS)
    for lev, near in ((25, (0.75, 1.0)), (21, (1.2, 3.6)), (19, (2.4, 3.6)), (15, (4.1, 3.6))):
        level_label(b, rl[lev], rf"{lev}", near)
    x0, x1, y0, y1 = ROOM_BOX
    b.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CURVE, closed=True)
    b.path([(5.0, 1.0), (5.0, 3.0)], color="white", width=2.4)
    b.path([(4.96, 1.0), (4.96, 3.0)], color="ink", width=style.CONSTR)
    b.path([(5.04, 1.0), (5.04, 3.0)], color="ink", width=style.CONSTR)
    b.path([(0.0, 1.55), (0.12, 1.55), (0.12, 2.45), (0.0, 2.45)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    b.path([(3.2, 0.0), (4.0, 0.0)], color="white", width=2.4)          # the door of fig:grd-opening
    b.path([(3.2, 0.0), (3.2, 0.8)], color="ink", width=style.VECTOR)
    b.text((0.18, 2.7), "heater", pos="above right", size="footnotesize", halo=True)
    b.text((4.9, 3.05), "window", pos="above left", size="footnotesize", halo=True)
    b.caption = r"the room, in $^\circ$C"
