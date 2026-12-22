"""F3, Chapter 6, fig:dvc-paddle-wheel. Why a small paddle wheel turns at half the curl, eq:dvc-paddle.

The flow v_x = u0 + s y with u0 = 1.0 and s = 0.8 (units of the drawing), and a wheel of two arms of half length
l = 0.5 at the origin. (a) The flow carries the top end of the vertical arm at u0 + s l = 1.4 and its bottom end at
u0 - s l = 0.6, so that arm turns clockwise at s; both ends of the horizontal arm move at u0, and it does not turn
(asserted). (b) After a short time the line of water along the vertical arm has turned clockwise by the angle theta,
the line along the horizontal arm by none, and the rigid wheel sits halfway, at theta/2: the mean of the two.
"""

import math

import numpy as np
from _f3_06 import arrow_grid, turn

from phb.figlib import FULL, figure, style, tint

U0, S, LA = 1.0, 0.8, 0.5


def flow(x, y):
    return np.array([U0 + S * y, 0.0])


assert abs(flow(0, LA)[0] - 1.4) < 1e-12 and abs(flow(0, -LA)[0] - 0.6) < 1e-12
assert flow(-LA, 0)[0] == flow(LA, 0)[0]
TH = 32.0                                   # degrees, the turn of the vertical line of water in (b)

ALT = ("Two drawings of a paddle wheel with two arms at right angles, in a flow to the right that is faster higher "
       "up; faint arrows in the background grow longer upward. (a) At the top end of the vertical arm a long arrow "
       "points right, and at its bottom end a short arrow points right; a curved arrow shows that arm turning "
       "clockwise. At the two ends of the horizontal arm the arrows are the same length. (b) A dashed line of water "
       "that started vertical has turned clockwise by the angle theta; the horizontal dashed line has not turned. "
       "The wheel sits halfway between, turned clockwise by theta over 2.")


def background(c):
    arrow_grid(c, flow, np.arange(-1.2, 1.25, 0.6), (-0.95, -0.27, 0.27, 0.95), scale=0.32, cap=0.6,
               color="muted", width=style.CTRL, skip=lambda x, y: abs(x) < 0.1 and abs(y) < 0.5)


def wheel(c, ang, color="ink"):
    for k in range(2):
        a = math.radians(ang + 90 * k)
        u = np.array([math.cos(a), math.sin(a)])
        c.path([-LA * u, LA * u], color=color, width=style.CURVE)
        for e in (-1, 1):
            n = np.array([-u[1], u[0]])
            c.path([e * LA * u - 0.1 * n, e * LA * u + 0.1 * n], color=color, width=style.CURVE)
    c.circle((0, 0), 0.05, color=color, width=style.AXIS, fill="white")


@figure("f3-06-paddle-wheel", size=(FULL, 2.1), panels=2, alt=ALT)
def paddle_wheel(a, b):
    for c in (a, b):
        c.view(-1.55, 1.55, -1.1, 1.1)
        background(c)
    wheel(a, 0.0)
    k = 0.45
    for p in ((0, LA), (0, -LA), (LA, 0)):
        v = flow(*p)
        a.arrow(p, (p[0] + k * v[0], p[1]), color="accent", width=style.CURVE)
    a.arrow((-LA - k * U0, 0), (-LA, 0), color="accent", width=style.CURVE)
    turn(a, (0, 0), 0.72, -1, a0=62, span=56)
    a.label((k * flow(0, LA)[0], LA), "u_0 + s\\ell", pos="right")
    a.label((k * flow(0, -LA)[0], -LA), "u_0 - s\\ell", pos="right")
    a.caption = "the flow at the four ends"

    t = math.radians(TH)
    up = np.array([math.sin(t), math.cos(t)])
    b.path([-0.62 * up, 0.62 * up], color="accent", width=style.VECTOR, dash="dashed")
    b.path([(-0.62, 0), (0.62, 0)], color="accent", width=style.VECTOR, dash="dashed")
    b.path([(0, -0.62), (0, 0.62)], color="muted", width=style.CONSTR, dash="dotted")
    wheel(b, -TH / 2)
    b.angle((0, 0), 0.62 * up, (0, 0.62), label="\\theta", r=26)
    m = np.array([math.sin(t / 2), math.cos(t / 2)])
    b.angle((0, 0), -LA * m, (0, -0.62), label="\\theta/2", r=26)
    b.caption = "the wheel at the mean"
