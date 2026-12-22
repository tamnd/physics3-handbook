"""E3, Chapter 3, fig:lns-ball (ex:lns-ball). Parallel rays through a glass ball, D = 10 mm and n = 1.52, centre C at
the origin, units mm. Each ray is traced exactly with Snell's law at both surfaces (ball_ray of _e3_03). The paraxial
focus F is BALL_EFL = 7.31 mm from C and BALL_BFL = 2.31 mm behind the ball (asserted in _e3_03). The rays at the
heights 1.5, 2.25, 3 and 4 mm cross the axis at 7.13, 6.89, 6.55 and 5.89 mm from C: the outer rays cross closer to the
ball (asserted).
"""

import numpy as np

from _e3_03 import BALL_BFL, BALL_D, BALL_EFL, W, axis, ball_ray, glass
from phb.figlib import figure, style
from phb.figlib import physics as ph

R = BALL_D / 2
assert round(BALL_EFL, 2) == 7.31 and round(BALL_BFL, 2) == 2.31
HS = (1.5, 2.25, 3.0, 4.0)
X0, X1 = -7.0, 10.0


def crossing(h):
    _, _, q2, end = ball_ray(h, x0=X0, x1=X1)
    d = end - q2
    return q2[0] - q2[1] * d[0] / d[1]


CROSS = [crossing(h) for h in HS]
assert all(a > b for a, b in zip(CROSS, CROSS[1:])) and all(x < BALL_EFL for x in CROSS)
assert [round(x, 2) for x in CROSS] == [7.13, 6.89, 6.55, 5.89]

ALT = ("A glass ball 10 millimetres across, with its centre C on the axis. Parallel rays come from the left at "
       "several heights above and below the axis. Each ray bends at the front and at the back of the ball and "
       "crosses the axis behind it. The rays near the axis cross at the focus F, 2.31 millimetres behind the ball. "
       "The outer rays cross the axis closer to the ball.")


@figure("e3-03-ball", size=(W(0.75), 2.6), alt=ALT)
def ball(c):
    c.view(X0, X1 + 0.2, -5.6, 5.4)
    a = np.radians(np.linspace(0, 360, 145)[:-1])
    glass(c, [(R * np.cos(t), R * np.sin(t)) for t in a])
    c.circle((0.0, 0.0), R, color="ink", width=style.VECTOR)
    axis(c, X0, X1)
    for h in HS:
        for s in (1, -1):
            p0, q1, q2, end = ball_ray(s * h, x0=X0, x1=X1)
            c.arrow(p0, p0 + (2.0, 0.0), color="accent", width=style.VECTOR)
            c.path([p0 + (2.0, 0.0), q1, q2, end], color="accent", width=style.VECTOR)
    c.point((0.0, 0.0), "C", pos="below")
    c.point((BALL_EFL, 0.0))
    c.label((BALL_EFL, -0.86), "F", pos="center")
    ph.dimension(c, (BALL_EFL, -3.4), (R, -3.4), fr"{BALL_BFL:.2f}\ \mathrm{{mm}}")
