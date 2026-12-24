"""S15, Chapter 2, fig:wrk-three-cases (sec:wrk-force-and-distance). Three ways to deal with a bag, drawn in metres
at one scale: a bag 0.4 m by 0.3 m held 0.45 m above a level floor, with the push of the hand as a solid arrow up
from the grip (0.6 m, not to scale) and the displacement as an open arrow (0.8 m). (a) Held still: the push and no
displacement. (b) Carried along at a steady speed: the push up and the displacement along the floor, both from the
grip, with the mark of the right angle between them. (c) Lifted at a steady speed: the push up from the grip and the
displacement up, beside the bag; the angle between them is zero.
"""

from _s15_02b import bag, open_arrow

from phb.figlib import figure
from phb.figlib import physics as ph

BW, BH, Y = 0.4, 0.3, 0.6      # the bag and the height of its middle (m)
F, D = 0.6, 0.8                # the lengths of the push and of the displacement drawn

ALT = ("Three panels, each with a bag above a level floor and a solid arrow pointing straight up from its handle, "
       "marked push. (a) Held still: there is no other arrow. (b) Carried along: an open arrow points to the right "
       "from the handle, along the floor, with a square mark of a right angle between it and the push. (c) "
       "Lifted: an open arrow beside the bag points straight up, the same way as the push.")


def scene(c):
    ph.ground(c, -0.45, 1.05, 0.0)
    g, box = bag(c, (0.0, Y), BW, BH)
    c.text(tuple(ph.force(c, g, (0.0, F), kind="push")), "push", pos="above", gap=2)
    return g, box


@figure("s15-02-three-cases", size=(5.1, 1.9), panels=3, alt=ALT)
def three_cases(a, b, c):
    a.caption = "held still"
    scene(a)
    b.caption = "carried along"
    g, _ = scene(b)
    open_arrow(b, tuple(g), (g[0] + D, g[1]), w=0.03, head=0.12)
    b.right_angle(tuple(g), (g[0] + 1.0, g[1]), (g[0], g[1] + 1.0), s=6)
    c.caption = "lifted"
    g, box = scene(c)
    x = box[1][0] + 0.18
    open_arrow(c, (x, box[0][1]), (x, box[0][1] + D), w=0.03, head=0.12)
