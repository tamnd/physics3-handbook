"""R1, Chapter 12, fig:eqv-opening. A closed room on the Earth and a rocket far out in space.

Each room has the height h, a clock on the floor and a clock under the ceiling. (a) The room stands on the ground,
and gravity g points down. (b) The rocket has no star or planet near it; its engine gives it the proper
acceleration g upward. In each room a ball let go from rest falls to the floor, drawn at five equal steps of time:
its drops from the start grow as 0, 1, 4, 9, 16 times the first one, the same in both rooms. The floor clock sends a
flash of light (dashed) up to the ceiling clock.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = 0.62             # the half width of a room
H = 1.6              # the height of a room
DROP = 0.07          # the first drop of the ball
BALL = [1.32 - DROP * k * k for k in range(5)]
assert BALL[-1] > 0.15 and all(BALL[k] - BALL[k + 1] < BALL[k + 1] - BALL[k + 2] for k in range(3))

ALT = ("Two closed rooms side by side, each drawn as a tall rectangle with a small clock on the floor at the left "
       "and a small clock under the ceiling at the left. A dashed arrow, the flash, runs from the floor clock up "
       "to the ceiling clock. To the right inside each room, five dots show a falling ball at equal steps of "
       "time, with gaps that grow downward. A dimension at the left gives the height h. The first room stands on "
       "hatched ground, with an arrow g pointing down beside it. The second room is a rocket, with a nose cone "
       "on top and a flame below, and an arrow g pointing up beside it.")


def clock(c, p):
    x, y = p
    c.circle((x, y), 0.08, color="ink", width=style.VECTOR)
    c.segment((x, y), (x, y + 0.055), color="ink", width=style.CTRL)
    c.segment((x, y), (x + 0.04, y), color="ink", width=style.CTRL)


def room(c):
    c.path([(-W, 0), (W, 0), (W, H), (-W, H)], color="ink", width=style.AXIS, closed=True)
    clock(c, (-0.3, 0.13))
    clock(c, (-0.3, H - 0.13))
    c.arrow((-0.3, 0.24), (-0.3, H - 0.24), color="accent", width=style.VECTOR, dash="dashed")
    for k, y in enumerate(BALL):
        c.point((0.28, y), r=2.2, hollow=k > 0)
    ph.dimension(c, (-W - 0.16, 0), (-W - 0.16, H), "h", offset=0.0)


@figure("r1-12-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-1.0, 1.15, -0.35, 2.05)
    room(a)
    ph.ground(a, -0.9, 0.9, 0.0)
    a.arrow((0.88, 1.1), (0.88, 0.5), color="ink", width=style.VECTOR, label=r"\mathbf{g}", pos="right")
    a.caption = "on the Earth"
    room(b)
    b.polygon([(-W, H), (0.0, H + 0.38), (W, H)], color="ink", width=style.AXIS)
    b.polygon([(-0.25, 0.0), (0.0, -0.3), (0.25, 0.0)], color="accent", width=style.VECTOR)
    b.arrow((0.88, 0.5), (0.88, 1.1), color="ink", width=style.VECTOR, label=r"g", pos="right")
    b.caption = "in a rocket far from all stars"
