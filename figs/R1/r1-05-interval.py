"""R1, Chapter 5, fig:std-interval. The three kinds of pairs of events on the diagram of S, in metres.

The two rays of light x = +-ct through O cut the diagram into four parts. The parts above and below O, between the
rays, are shaded: an event there forms a timelike pair with O. An event on a ray forms a lightlike pair, and an event
to the left or the right a spacelike pair. The hyperbolas of eq:std-hyperbola join the events at one interval from O:
s^2 = 1 m^2 on the upper and lower branches, s^2 = -1 m^2 on the side branches.
"""

import math

from _r1_05 import axes_st, hyperbola_side, hyperbola_up, light

from phb.figlib import FULL, figure, style

R = 2.4
assert abs(R ** 2 - (R ** 2 - 1) - 1) < 1e-12

ALT = ("A spacetime diagram with x across and c t up, both from minus 2.4 to 2.4 metres. Two grey dashed rays of "
       "light cross at the origin O and cut the diagram into four parts. The parts above and below O, between the "
       "rays, are shaded and labelled timelike. The parts to the left and to the right are labelled spacelike, and "
       "a ray is labelled lightlike. Four hyperbola branches lie inside the parts: the upper and lower ones cross "
       "the c t axis at 1 and minus 1 and are labelled s squared equal to 1, and the side ones cross the x axis at "
       "1 and minus 1 and are labelled s squared equal to minus 1.")


@figure("r1-05-interval", size=(0.8 * FULL, 3.1), alt=ALT)
def interval(c):
    c.view(-3.0, 3.3, -2.75, 2.85)
    for s in (1.0, -1.0):
        c.region([(0.0, 0.0), (R, s * R), (-R, s * R)], color="accent")
    axes_st(c, -R, R, -R, R)
    light(c, (-R, -R), (R, R))
    light(c, (-R, R), (R, -R))
    xh = math.sqrt(R * R - 1.0) * 0.93
    hyperbola_up(c, -xh, xh, color="ink", width=style.VECTOR)
    c.path([(x, -math.sqrt(1.0 + x * x)) for x in [-xh + 2 * xh * i / 120 for i in range(121)]], color="ink",
           width=style.VECTOR)
    hyperbola_side(c, -xh, xh, color="ink", width=style.VECTOR)
    hyperbola_side(c, -xh, xh, sign=-1.0, color="ink", width=style.VECTOR)
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.label((0.0, 0.0), "O", pos="below left", gap=4)
    for k in (1.0, -1.0):
        c.tick((0.0, k), (1, 0))
        c.tick((k, 0.0), (0, 1))
    c.label((0.0, 1.0), "1", pos="above left", size="footnotesize", gap=2.6)
    c.label((1.0, 0.0), "1", pos="below right", size="footnotesize", gap=2.6)
    c.text((-0.75, 1.85), "timelike", pos="left", gap=0)
    c.text((-0.75, -1.85), "timelike", pos="left", gap=0)
    c.text((2.05, -1.0), "spacelike", pos="below", gap=4)
    c.text((-2.05, -1.0), "spacelike", pos="below", gap=4)
    c.text((R, R), "lightlike", pos="right", gap=3)
    c.label((0.9, math.sqrt(1.81)), "s^2 = 1", pos="above right", gap=3)
    c.label((math.sqrt(1 + 0.5 ** 2), 0.5), "s^2 = -1", pos="right", gap=3)
