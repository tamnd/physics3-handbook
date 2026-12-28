"""R1, Chapter 8, fig:emc-collision. The velocities of two equal balls in a glancing collision, with u = 0.5c and
v = 0.6c, drawn from one point, in units of c. Solid arrows before the collision, dashed after it.

(a) Alice's frame S: ball A moves along y at 0.5c and comes back; ball B, thrown along -y' at 0.5c in S', has
(0.6, -0.4) by eq:emc-ball-b (0.5/1.25 = 0.4) and leaves at (0.6, 0.4).
(b) Bob's frame S', which moves at 0.6c along x: the same picture turned by half a turn, with A and B swapped.
The momenta along y: gamma_u u = 0.57735 for A and gamma_w 0.4 = 1.25 x 1.1547 x 0.4 = 0.57735 for B.
"""

import math

from _r1_02 import gamma

from phb.figlib import FULL, figure, style

U, V = 0.5, 0.6
G_V = gamma(V)
BY = U / G_V
assert abs(BY - 0.4) < 1e-12
W = math.hypot(V, BY)
assert abs(gamma(W) - G_V * gamma(U)) < 1e-12
assert abs(gamma(W) * BY - gamma(U) * U) < 1e-12

# (before, after) for each ball, in units of c
S_A = ((0.0, U), (0.0, -U))
S_B = ((V, -BY), (V, BY))
P_A = ((-V, BY), (-V, -BY))      # S' is S turned by half a turn, with A and B swapped
P_B = ((0.0, -U), (0.0, U))

ALT = ("Two velocity diagrams side by side, in units of c, each with arrows drawn from one point. Solid arrows are "
       "the velocities before the collision and dashed arrows after it. In the first, Alice's frame, ball A has an "
       "arrow up to 0.5 and a dashed arrow down to minus 0.5. Ball B has an arrow to 0.6 and minus 0.4 and a "
       "dashed arrow to 0.6 and 0.4. The second, Bob's frame, is the first turned by half a turn, with A and B "
       "swapped: B goes down to minus 0.5 and comes back up, while A has an arrow to minus 0.6 and 0.4 and a "
       "dashed arrow to minus 0.6 and minus 0.4.")


def frame(c, x0, x1, xticks):
    """Axes at the left and the bottom of the panel, so that no arrow lies on an axis."""
    y0 = -0.72
    c.view(x0 - 0.3, x1 + 0.32, y0 - 0.3, 0.86)
    c.path([(x0, y0), (x1, y0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(x0, y0), (x0, 0.72)], color="ink", width=style.AXIS, arrow="->")
    for x in xticks:
        c.tick((x, y0), (0, 1))
        c.label((x, y0), f"{x:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for y in (-0.5, 0.0, 0.5):
        c.tick((x0, y), (1, 0))
        c.label((x0, y), f"{y:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((x1, y0), "u_x/c", pos="above left", gap=3)
    c.label((x0, 0.72), "u_y/c", pos="right", gap=4)


def balls(c, a, b, apos, bpos):
    """The arrows of the two balls from the origin, before solid and after dashed, with their names at the tips."""
    for (tip, dash) in zip(a, ("solid", "dashed")):
        c.path([(0.0, 0.0), tip], color="accent", width=style.VECTOR, dash=dash, arrow="->")
    for (tip, dash) in zip(b, ("solid", "dashed")):
        c.path([(0.0, 0.0), tip], color="ink", width=style.VECTOR, dash=dash, arrow="->")
    for tip, pos in zip(a, apos):
        c.label(tip, "A", pos=pos, color="accent", gap=3)
    for tip, pos in zip(b, bpos):
        c.label(tip, "B", pos=pos, gap=3)
    c.point((0.0, 0.0), color="ink", r=2.2)


@figure("r1-08-collision", size=(FULL, 2.6), panels=2, alt=ALT)
def collision(a, b):
    frame(a, -0.35, 0.95, (0.0, 0.5))
    balls(a, S_A, S_B, ("left", "left"), ("right", "right"))
    a.caption = "Alice's frame $S$"
    frame(b, -0.95, 0.35, (-0.5, 0.0))
    balls(b, P_A, P_B, ("left", "left"), ("right", "right"))
    b.caption = "Bob's frame $S'$"
