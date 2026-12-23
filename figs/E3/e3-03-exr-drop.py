"""E3, Chapter 3, fig:lns-exr-drop (exr:lns-drop). A drop of water drawn as a ball, D = 4.0 mm and n = 1.333 (N_WATER),
centre C at the origin, units mm. Each ray is traced exactly with Snell's law at both surfaces (ball_ray of _e3_03).
The paraxial focus F is nR/(2(n - 1)) = 4.00 mm from C; the rays at h = 0.2 and 0.4 mm cross the axis within 0.07 mm of it,
and the rays at h = 1.5 mm cross at 3.12 mm from C (eq:lns-ball-exact). These numbers are asserted but not printed:
the exercise asks for them.
"""

import math

import numpy as np

from _e3_03 import N_WATER, W, axis, ball_ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 4.0
R = D / 2
F = N_WATER * R / (2 * (N_WATER - 1))
X0, X1 = -5.0, 6.0
H_PAR, H_EDGE = 0.4, 1.5


def crossing(h):
    _, _, q2, end = ball_ray(h, D=D, n=N_WATER, x0=X0, x1=X1)
    d = end - q2
    return float(q2[0] - q2[1] * d[0] / d[1])


t1 = math.asin(H_EDGE / R)
t2 = math.asin(H_EDGE / R / N_WATER)
assert round(F, 2) == 4.00 and abs(crossing(H_EDGE) - H_EDGE / math.sin(2 * (t1 - t2))) < 1e-9
assert round(crossing(H_EDGE), 2) == 3.12 and 0 < F - crossing(H_PAR) < 0.07 and 0 < F - crossing(H_PAR / 2) < 0.07

ALT = ("A drop of water drawn as a ball with its centre C on the axis. Sunlight comes from the left as parallel rays. "
       "Two rays near the axis, above it, cross it at the focus F behind the drop. Two rays at the height h of 1.5 "
       "millimetres, above and below the axis, cross it closer to the drop.")


@figure("e3-03-exr-drop", size=(W(0.6), 1.35), alt=ALT)
def drop(c):
    c.view(-6.7, 6.2, -2.3, 2.75)
    a = np.radians(np.linspace(0, 360, 145)[:-1])
    c.region([(R * np.cos(t), R * np.sin(t)) for t in a], color="accent", k=0.88)  # water, as water() of _e3_02
    c.circle((0.0, 0.0), R, color="ink", width=style.VECTOR)
    axis(c, X0, X1)
    for h in (H_PAR / 2, H_PAR, H_EDGE, -H_EDGE):  # the near-axis rays above the axis only, to leave room for C
        p0, q1, q2, end = ball_ray(h, D=D, n=N_WATER, x0=X0, x1=X1)
        c.arrow(p0, p0 + (1.2, 0.0), color="accent", width=style.VECTOR)
        c.path([p0 + (1.2, 0.0), q1, q2, end], color="accent", width=style.VECTOR)
    c.point((0.0, 0.0), "C", pos="below right")
    c.point((F, 0.0))
    c.label((F, -0.9), "F", pos="center")
    ph.dimension(c, (-3.6, 0.0), (-3.6, H_EDGE), ext=False)
    c.label((-3.6, 1.0), r"h = 1.5\ \mathrm{mm}", pos="left", color="ink")  # above the middle, clear of the near-axis rays
    c.text((-4.9, 2.1), "sunlight", pos="right")
    c.text((0.0, R), "drop", pos="above")
