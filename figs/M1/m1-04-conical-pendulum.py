"""M1, Chapter 4, fig:conical-pendulum. A conical pendulum and the free-body diagram of its ball.

A ball on a string of length L moves on a horizontal circle of radius r = L sin(alpha), here with alpha = 30 degrees.
The tension of the string has the horizontal part F_T sin(alpha), toward the centre, and the vertical part
F_T cos(alpha), which holds the weight: F_T = m g / cos(alpha) = 1.15 m g. With L = 1.0 m the period is
T = 2 pi sqrt(L cos(alpha) / g) = 1.87 s.
"""

import math

from _m1_04 import BODY, G, TENSION, WEIGHT, add, body_dot, ceiling, force, mul, polar

from phb.figlib import FULL, figure, style

AL = 30.0
FT = 1 / math.cos(math.radians(AL))
T = 2 * math.pi * math.sqrt(1.0 * math.cos(math.radians(AL)) / G)
assert abs(FT - 1.155) < 1e-3 and abs(T - 1.867) < 1e-3

ALT = ("Left: a ball hangs from a fixed point on a string of length L, which makes the angle alpha with the vertical. "
       "The ball moves on a horizontal circle of radius r, drawn as an ellipse below the fixed point. Right: the "
       "free-body diagram of the ball: the weight down and the tension along the string, with its horizontal part "
       "toward the centre of the circle and its vertical part up.")


@figure("m1-04-conical-pendulum", size=(FULL, 2.6), panels=2, ratios=(1.0, 0.9), share=False, alt=ALT)
def conical(a, b):
    L = 3.0
    top = (0, 0)
    ceiling(a, -1.0, 1.0, 0)
    s, c = math.sin(math.radians(AL)), math.cos(math.radians(AL))
    r, h = L * s, L * c
    ball = (r, -h)
    a.segment(top, (0, -h - 0.4), color="muted", width=style.CTRL, dash="dashed")
    pts = [(r * math.cos(math.radians(t)), -h + 0.28 * r * math.sin(math.radians(t))) for t in range(0, 361, 4)]
    a.path(pts, color="muted", width=style.CTRL, dash="dashed")
    a.segment(top, ball, color="ink", width=style.VECTOR)
    a.circle(ball, 0.14, fill=BODY, color="ink", width=style.VECTOR)
    a.segment((0, -h), (r - 0.14, -h), color="muted", width=style.CTRL)
    a.label((r / 2, -h), "r", pos="below", size="footnotesize")
    a.label((r / 2 + 0.1, -h / 2), "L", pos="right", size="footnotesize")
    a.angle(top, (0, -1), ball, label="\\alpha", r=22)
    a.arrow(add(ball, (0, -0.28)), add(ball, (-0.7, -0.5)), color="ink", width=style.CTRL, label="\\mathbf{v}",
            pos="below")

    W = 1.6
    o = (0, 0)
    body_dot(b, o)
    force(b, o, (0, -W), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    tv = mul(W * FT, polar(1, 90 + AL))
    force(b, o, tv, "\\mathbf{F}_T", color=TENSION, pos="left")
    b.segment(o, (tv[0], 0), color=TENSION, width=style.CTRL, dash="dashed")
    b.segment((tv[0], 0), tv, color=TENSION, width=style.CTRL, dash="dashed")
    b.label((tv[0] / 2, 0), "F_T\\sin\\alpha", pos="below", size="footnotesize", color=TENSION)
    b.label((tv[0], tv[1] / 2), "F_T\\cos\\alpha", pos="left", size="footnotesize", color=TENSION)
    b.arrow((0.3, -2.0), (-0.9, -2.0), color="muted", width=style.CTRL)
    b.text((-0.3, -2.0), "to the centre", pos="below", size="footnotesize", color="muted")
