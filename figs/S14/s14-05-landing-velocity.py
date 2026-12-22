"""S14, Chapter 5, fig:tdm-landing-velocity. The velocity of the ball of ex:tdm-table-ball when it reaches the floor,
as the sum of its two parts, to scale (0.55 in per m/s): v_x = 1.5 m/s across and v_y = -3.962 m/s down, so the
speed is sqrt(1.5^2 + 3.962^2) = 4.236 m/s (LAUNCH of _s14_05b). The open arrows are velocities: the two parts head
to tail, and their sum from the ball. The dashed curve is the last 0.20 m across of the path, drawn to another scale
(1.5 in per metre) but with the same scale across and down, so the sum lies along it.
"""

from _s14_02a import open_arrow
from _s14_04a import ball
from _s14_05b import G, LAUNCH_R, LAUNCH_SPEED, LAUNCH_V, LAUNCH_VY

from phb.figlib import figure, style

U = 0.55              # in per m/s
KP = 1.5              # in per metre for the path
P = (0.6, 2.55)       # the ball, at the end of the path

ALT = ("The end of the path of a ball as a dashed curve that comes down steeply from the upper left to a ball. "
       "From the ball an open arrow points right, marked v_x = 1.5 m/s. From its tip a longer open arrow points "
       "straight down, marked v_y = -3.96 m/s, with a right angle mark at the corner. A third open arrow goes "
       "from the ball to the tip of the downward arrow, steeply down and to the right, along the path, marked v = "
       "4.24 m/s.")


def path_y(x):
    """The height (m) of the centre of the ball above the floor, for x (m) from the edge, with no air."""
    return 0.8 - G * x * x / (2 * LAUNCH_V ** 2)


@figure("s14-05-landing-velocity", size=(3.5, 3.3), alt=ALT)
def landing_velocity(c):
    xs = [LAUNCH_R - 0.2 + 0.2 * k / 40 for k in range(41)]
    c.path([(P[0] + KP * (x - LAUNCH_R), P[1] + KP * path_y(x)) for x in xs], color="muted", width=style.CURVE,
           dash="dashed")
    ball(c, P, r=0.06, fill="accent!60")
    q = (P[0] + U * LAUNCH_V, P[1])
    r = (q[0], P[1] + U * LAUNCH_VY)
    open_arrow(c, P, q, w=0.035, head=0.14)
    open_arrow(c, q, r, w=0.035, head=0.14)
    open_arrow(c, P, r, color="ink", w=0.035, head=0.14)
    c.right_angle(q, P, r)
    c.label(((P[0] + q[0]) / 2, P[1]), r"v_x = 1.5\,\mathrm{m/s}", pos="above", gap=6)
    c.label((q[0], (q[1] + r[1]) / 2), r"v_y = -3.96\,\mathrm{m/s}", pos="right", gap=6)
    c.label(((P[0] + r[0]) / 2, (P[1] + r[1]) / 2), rf"v = {LAUNCH_SPEED:.2f}\,\mathrm{{m/s}}", pos="left", gap=8)
