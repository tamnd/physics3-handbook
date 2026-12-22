"""B1, Chapter 1, fig:kck-exr-wall, for exr:kck-wall-height. A free kick with no air, seen from the side: the ball is
a point that starts on the ground, the wall is 2.0 m high (a model value) at 9.15 m, and the crossbar is 2.44 m high
at 25 m (IFAB Law 1). The path drawn is one kick at 30 m/s and 16 degrees, which clears the wall and passes over the
bar. The asserts check its heights at the wall and at the bar."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, V0, EL = 9.80665, 30.0, 16.0
WALL_X, WALL_H, BAR_X, BAR_H = 9.15, 2.0, 25.0, 2.44


def z(x):
    t = math.radians(EL)
    return x * math.tan(t) - G * x * x / (2 * (V0 * math.cos(t)) ** 2)


assert abs(z(WALL_X) - 2.130) < 1e-3 and z(WALL_X) > WALL_H
assert abs(z(BAR_X) - 3.484) < 1e-3 and z(BAR_X) > BAR_H

ALT = ("A side view of a free kick, with the distance x in metres from 0 to 27 and the height z in metres from 0 to "
       "4. A wall stands at 9.15 metres, 2 metres high, and a goal post at 25 metres holds the crossbar 2.44 "
       "metres up. A curve starts on the ground at 0, passes just over the wall, and passes the goal line about 3.5 "
       "metres up, over the bar.")


@figure("b1-01-exr-wall", size=(4.4, 2.0), aspect="auto", alt=ALT)
def wall(c):
    ph.plot_frame(c, 0, 27, 0, 4, x="x", xunit="m", y="z", yunit="m", xticks=[0, 5, 10, 15, 20, 25],
                  yticks=[0, 1, 2, 3, 4])
    c.region([(WALL_X - 0.3, 0), (WALL_X + 0.3, 0), (WALL_X + 0.3, WALL_H), (WALL_X - 0.3, WALL_H)], color="muted",
             k=0.6)
    c.text((WALL_X + 0.3, 1.0), "wall", pos="right")
    c.segment((BAR_X, 0), (BAR_X, BAR_H), color="ink", width=1.4)
    c.segment((BAR_X, BAR_H), (BAR_X + 1.2, BAR_H), color="ink", width=1.4)
    c.text((BAR_X, 1.0), "bar", pos="left")
    c.curve([(x, z(x)) for x in [27 * k / 200 for k in range(201)]], color="accent")
