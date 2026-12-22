"""S14, Chapter 3, fig:acc-signs. The four cases of the signs of v and a, with arrows on a car.

The axis x points right in each panel. The open arrow is the velocity and the thin solid arrow is the acceleration.
Left column: v and a have the same sign, so the car speeds up. Right column: opposite signs, so the car slows down.
The lengths of the arrows show only the directions; they are not to scale.
"""

from _s14_03a import acc_arrow, open_arrow

from phb.figlib import FULL, figure, school, style

CASES = [(+1, +1), (+1, -1), (-1, -1), (-1, +1)]
WORDS = {True: "speeds up", False: "slows down"}
SIGN = {+1: ">", -1: "<"}

ALT = ("Four panels, each with a car on a road and an axis x that points right under it. In each panel an open "
       "arrow marked v and a thin solid arrow marked a are drawn above the car. Top left: the car faces right, v and "
       "a both point right, marked v > 0 and a > 0: speeds up. Top right: the car faces right, v points right and a "
       "points left, marked v > 0 and a < 0: slows down. Bottom left: the car faces left, v and a both point left, "
       "marked v < 0 and a < 0: speeds up. Bottom right: the car faces left, v points left and a points right, "
       "marked v < 0 and a > 0: slows down.")


@figure("s14-03-signs", size=(FULL, 3.0), panels=4, cols=2, alt=ALT)
def signs(*cs):
    for c, (sv, sa) in zip(cs, CASES):
        school.road(c, 0.0, 4.2, y=0.0, width=0.3)
        school.car(c, (2.1, 0.0), s=1.1, color="accent", left=sv < 0)
        open_arrow(c, (2.1 - 0.75 * sv, 1.0), (2.1 + 0.75 * sv, 1.0), w=0.045, head=0.22)
        c.label((2.1 + 0.75 * sv, 1.0), "v", pos="right" if sv > 0 else "left", color="accent", gap=3)
        acc_arrow(c, (2.1 - 0.45 * sa, 1.4), (2.1 + 0.45 * sa, 1.4))
        c.label((2.1 + 0.45 * sa, 1.4), "a", pos="right" if sa > 0 else "left", gap=3)
        y = -0.38
        c.path([(0.3, y), (4.2, y)], color="ink", width=style.AXIS, arrow="->")
        c.label((4.2, y), "x", pos="right", gap=2)
        c.text((2.1, 1.65), rf"$v {SIGN[sv]} 0$ and $a {SIGN[sa]} 0$: {WORDS[sv == sa]}", pos="above")
