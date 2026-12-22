"""S14, Chapter 2, fig:vel-opening. Two cars on a straight road at 50 km/h, going opposite ways (not to scale).

The road runs from south (left) to north (right), and the x axis under it points north. The open arrows are the two
velocities, the same length (the same speed) and opposite ways: +50 km/h and -50 km/h.
"""

from _s14_02a import open_arrow

from phb.figlib import FULL, figure, school, style

ALT = ("A straight road seen from the side, with a car on the left that faces right and a car on the right that faces "
       "left. Above each car is an open arrow of the same length: the left one points right and is marked v = +50 "
       "km/h, the right one points left and is marked v = -50 km/h. Under the road a thin axis x points right, with "
       "the origin 0 at its left end, the word south at the left and the word north at the right.")


@figure("s14-02-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    school.road(c, 0.0, 10.0, y=0.0, width=0.35)
    school.car(c, (2.6, 0.0), s=1.7, color="accent")
    school.car(c, (7.4, 0.0), s=1.7, color="muted", left=True)
    open_arrow(c, (1.8, 1.45), (4.0, 1.45))
    open_arrow(c, (8.2, 1.45), (6.0, 1.45))
    c.label((2.9, 1.65), r"v = +50\,\mathrm{km/h}", pos="above", color="accent")
    c.label((7.1, 1.65), r"v = -50\,\mathrm{km/h}", pos="above", color="accent")
    y = -0.65
    c.path([(0.4, y), (10.2, y)], color="ink", width=style.AXIS, arrow="->")
    c.tick((0.8, y), (0, 1))
    c.label((0.8, y), "0", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((10.2, y), "x", pos="right", gap=2)
    c.text((0.4, y), "south", pos="left")
    c.text((9.4, y), "north", pos="below")
