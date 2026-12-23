"""F1, Chapter 11, fig:phe-dropper. A drop hangs from the tip of a glass dropper of outer radius r. The surface pulls up
all around the edge of the tip with gamma per length, and the weight mg pulls down (eq:phe-tate). The shape of the
drop, a ball with a neck, is drawn by hand.
"""

import math

from phb.figlib import WIDE, figure, style, tint

X0, TIP, TOP = 2.1, 1.95, 2.75                     # the axis, the level of the tip and the top of the drawn tube
R_OUT, R_IN = 0.24, 0.16                           # the outer and the inner radius of the tube
RB = 0.5                                           # the radius of the ball of the drop
YC = TIP - 0.66                                    # its centre
BETA = math.radians(50)                            # where the neck joins the ball


def bezier(p0, p1, p2, p3, n=20):
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, cc, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3
        out.append((a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]))
    return out


def outline():
    """The right side from the edge of the tip down the neck and round the ball to the bottom, then the left side."""
    j = (X0 + RB * math.cos(BETA), YC + RB * math.sin(BETA))
    d = (math.sin(BETA), -math.cos(BETA))
    neck = bezier((X0 + R_OUT, TIP), (X0 + R_OUT, TIP - 0.1), (j[0] - 0.12 * d[0], j[1] - 0.12 * d[1]), j)
    ball = [(X0 + RB * math.cos(t), YC + RB * math.sin(t))
            for t in [BETA - (BETA + math.pi / 2) * i / 30 for i in range(1, 31)]]
    right = neck + ball
    left = [(2 * X0 - x, y) for x, y in reversed(right[:-1])]
    return right + left


ALT = ("A glass tube held upright, with liquid in it, ends at a tip. A drop of light blue liquid hangs from the tip: "
       "a narrow neck at the tip and a round ball under it. A double arrow across the tip from its middle to its outer "
       "edge is marked r. Two arrows in the accent point up from the two outer edges of the tip, each marked gamma. A "
       "black arrow points down from the middle of the ball, marked mg.")


@figure("f1-11-dropper", size=(WIDE, 2.8), alt=ALT)
def dropper(c):
    c.polygon([(X0 - R_IN, TIP), (X0 + R_IN, TIP), (X0 + R_IN, TOP - 0.25), (X0 - R_IN, TOP - 0.25)],
              fill=tint("series1", 0.7), color=None)
    c.polygon(outline(), fill=tint("series1", 0.7), color="series1", width=1.0)
    for s in (-1, 1):
        c.polygon([(X0 + s * R_IN, TIP), (X0 + s * R_OUT, TIP), (X0 + s * R_OUT, TOP), (X0 + s * R_IN, TOP)],
                  fill=tint("ink", 0.8), color="muted", width=style.CTRL)
    for s in (-1, 1):
        p = (X0 + s * (R_OUT + 0.05), TIP - 0.04)
        q = (p[0], TIP + 0.42)
        c.arrow(p, q, color="accent", width=1.2)
        c.label(q, r"\gamma", pos="left" if s < 0 else "right", color="accent")
    c.arrow((X0, TIP - 0.1), (X0 + R_OUT, TIP - 0.1), both=True, width=style.CTRL)
    c.label((X0 + R_OUT / 2, TIP - 0.1), "r", pos="below", gap=2)
    c.point((X0, YC), r=1.6)
    c.arrow((X0, YC), (X0, YC - RB - 0.4), color="ink", width=1.2)
    c.label((X0, YC - RB - 0.4), "mg", pos="right", gap=3)
