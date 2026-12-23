"""S14, Chapter 13, fig:nla-atwood-1784 (03-nla-atwood). Atwood's machine of 1784, redrawn as plain lines from Fig. 78
of the folding plate at the end of his book (atwood1784, the plate drawn by T. Malton): a tall pillar on a cross foot;
on top, a wheel that turns on four friction wheels; a silk line over the wheel holds box A by the vertical scale and
box B on the other side; on the scale a ring stops the bar on A and a stage stops box A; a seconds pendulum hangs by
the pillar. The drawing is a sketch, not to scale.
"""

import math

from phb.figlib import figure, style

ALT = ("A line drawing of an old machine. A tall pillar stands on a cross foot. At the top is a large wheel with "
       "spokes, marked wheel, with small wheels under its axle. A line goes over the large wheel. On "
       "the left it holds a box marked A with a small bar on top, beside a tall vertical scale marked scale. Lower "
       "on the scale is an open ring marked ring and, under it, a small flat stage marked stage. On the right the "
       "line holds a box marked B. A pendulum, a rod with a heavy ball, hangs from the right end of the top, marked "
       "pendulum.")

W = 0.55                 # the radius of the big wheel
TOP = 3.3                # the height of the axle
X_A, X_B = -W, W         # the two parts of the line
SCALE = -0.85            # the x of the scale


def wheel(c, centre, r, spokes):
    c.circle(centre, r, color="ink", width=style.VECTOR)
    c.circle(centre, 0.035, color="ink", width=style.VECTOR, fill="ink")
    for k in range(spokes):
        t = 2 * math.pi * k / spokes
        c.path([centre, (centre[0] + r * math.cos(t), centre[1] + r * math.sin(t))], color="ink", width=style.CONSTR)


def box(c, x, y, w=0.24, h=0.3):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h), (x - w / 2, y - h)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!25")


@figure("s14-13-atwood-1784", size=(3.6, 3.5), alt=ALT)
def atwood_1784(c):
    # the cross foot and the pillar
    c.path([(-0.9, 0.0), (0.9, 0.0)], color="ink", width=style.VECTOR)
    c.path([(-0.5, 0.12), (0.5, 0.12)], color="ink", width=style.VECTOR)
    for x in (-0.8, 0.8):
        c.path([(x, 0.0), (x, -0.06)], color="ink", width=style.VECTOR)
    c.path([(0.0, 0.12), (0.1, 0.12), (0.1, TOP - 0.45), (-0.1, TOP - 0.45), (-0.1, 0.12)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!15")
    # the platform, the friction wheels and the big wheel
    c.path([(-0.75, TOP - 0.45), (1.1, TOP - 0.45), (1.1, TOP - 0.38), (-0.75, TOP - 0.38)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!15")
    for dx in (-0.12, 0.12):
        c.circle((dx, TOP - 0.17), 0.1, color="ink", width=style.VECTOR)
        c.path([(dx, TOP - 0.27), (dx, TOP - 0.38)], color="ink", width=style.CONSTR)
    wheel(c, (0.0, TOP), W, 12)
    c.label((0.0, TOP + W), "wheel", pos="above", gap=3)
    # the line and the two boxes
    ya, yb = 2.1, 1.05
    c.path([(X_A, TOP), (X_A, ya)], color="ink", width=style.CONSTR)
    c.path([(X_B, TOP), (X_B, yb)], color="ink", width=style.CONSTR)
    box(c, X_A, ya)
    c.path([(X_A - 0.18, ya + 0.04), (X_A + 0.18, ya + 0.04)], color="ink", width=style.VECTOR)  # the bar on A
    c.label((X_A + 0.12, ya - 0.15), "A", pos="right", gap=3)
    box(c, X_B, yb)
    c.label((X_B + 0.12, yb - 0.15), "B", pos="right", gap=3)
    # the scale with its marks, the ring and the stage
    c.path([(SCALE, 0.12), (SCALE, TOP - 0.45)], color="ink", width=style.VECTOR)
    for k in range(17):
        y = 0.3 + 0.15 * k
        c.path([(SCALE, y), (SCALE + (0.07 if k % 4 == 0 else 0.04), y)], color="ink", width=style.CONSTR)
    c.label((SCALE, 2.6), "scale", pos="left", gap=3)
    yr, ys = 1.35, 0.75
    c.path([(SCALE, yr), (X_A - 0.13, yr)], color="ink", width=style.CONSTR)
    c.circle((X_A, yr), 0.11, color="ink", width=style.VECTOR)
    c.label((SCALE, yr), "ring", pos="left", gap=3)
    c.path([(SCALE, ys), (X_A, ys)], color="ink", width=style.CONSTR)
    c.path([(X_A - 0.16, ys), (X_A + 0.16, ys)], color="ink", width=2 * style.VECTOR)
    c.label((SCALE, ys), "stage", pos="left", gap=3)
    # the seconds pendulum by the pillar
    pv = (1.0, TOP - 0.45)
    bob = (1.0, 1.5)
    c.path([pv, bob], color="ink", width=style.CONSTR)
    c.circle(bob, 0.09, color="ink", width=style.VECTOR, fill="muted!40")
    c.label((1.0, 1.41), "pendulum", pos="below", gap=3)
    c.view(-1.6, 1.6, -0.15, TOP + W + 0.3)
