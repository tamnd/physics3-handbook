"""M1, Chapter 1, fig:exr-balcony-throw. A ball thrown straight up at 10 m/s from a balcony 15 m above the ground.

Drawn to scale in metres: the wall from 0 to 17 m, the balcony at 15 m, the y axis on the right with its origin at the
ground. The path of the ball is a dotted line up and down beside the balcony; its top (20.1 m) is not marked, because
the problem asks for it.
"""

from _m1_01 import ball

from phb.figlib import figure, style

H, V0 = 15.0, 10.0
assert H + V0 ** 2 / (2 * 9.81) < 21

ALT = ("A side view of a building with a balcony 15 metres above the ground. A ball beside the edge of the balcony "
       "has an arrow up marked v nought equals 10 metres per second. A dotted line goes up from the ball and down to "
       "the ground. A vertical y axis on the right starts at the ground, with marks at 0 and 15 metres.")


@figure("m1-01-exr-balcony-throw", size=(2.1, 3.0), alt=ALT)
def balcony(c):
    c.segment((-7, 0), (6.5, 0), color="ink", width=style.AXIS)
    c.polygon([(-6, 0), (-1, 0), (-1, 17), (-6, 17)], fill="light", color="muted", width=style.CTRL)
    c.segment((-1, H), (1.0, H), color="ink", width=style.VECTOR)
    c.segment((1.0, H), (1.0, H + 1.0), color="ink", width=style.CTRL)
    c.path([(2.2, H + 0.9), (2.2, 20.0)], color="muted", width=style.CTRL, dash="dotted")
    c.path([(2.9, 20.0), (2.9, 0.3)], color="muted", width=style.CTRL, dash="dotted")
    ball(c, (2.2, H + 0.5), 0.45)
    c.arrow((2.2, H + 1.1), (2.2, H + 5.0), color="ink", label="v_0 = 10\\,\\mathrm{m/s}", pos="left")
    c.path([(6.5, 0), (6.5, 22)], color="ink", width=style.AXIS, arrow="->")
    c.label((6.5, 22), "y", pos="right")
    c.tick((6.5, 0), (1, 0))
    c.label((6.5, 0), "0", pos="right", size="footnotesize")
    c.tick((6.5, H), (1, 0))
    c.label((6.5, H), "15\\,\\mathrm{m}", pos="right", size="footnotesize")
    c.helper((1.0, H), (6.5, H))
