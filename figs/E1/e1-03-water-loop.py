"""E1, Chapter 3, fig:gau-water-loop. Water flows to the right with a uniform velocity through a loop seen edge on.
The flow lines are 0.2 apart; the lines that pass through the loop are counted (assert): 10 when the loop faces the
flow, and the number for the tilted loop is close to 10 cos(theta), the loop's shadow on a plane across the flow."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

L = 2.0                       # the width of the loop
THETA = 55.0                  # the tilt of the normal from the flow, degrees
YS = [round(-1.3 + 0.2 * i, 3) for i in range(14)]


def through(y, half):
    return abs(y) < half


N0 = sum(through(y, L / 2) for y in YS)
N1 = sum(through(y, L / 2 * math.cos(math.radians(THETA))) for y in YS)
assert N0 == 10 and abs(N1 - 10 * math.cos(math.radians(THETA))) <= 1

ALT = ("Two side views of water flowing to the right through a loop seen edge on. (a) The loop stands across the "
       "flow, its normal along the flow, and ten flow lines pass through it. (b) The loop is tilted so that its "
       "normal makes an angle theta with the flow; only six lines pass through it, as many as pass through its "
       "shadow, of size A cos theta, on a plane across the flow.")


def panel(c, theta, n):
    t = math.radians(theta)
    half = L / 2
    shadow = half * math.cos(t)
    for y in YS:
        inside = through(y, shadow)
        col = "ink" if inside else "muted"
        w = style.VECTOR if inside else style.CONSTR
        c.path([(-2.0, y), (2.0, y)], color=col, width=w)
        c.arrow((1.55, y), (1.75, y), color=col, width=w)
    tip = np.array([math.sin(t), math.cos(t)]) * half       # the loop: a segment through 0 at the angle theta
    c.path([-tip, tip], color="accent", width=2.2)
    nvec = np.array([math.cos(t), -math.sin(t)]) * 0.9
    c.arrow((0, 0), nvec, color="accent", width=style.VECTOR, label=r"\hat{\mathbf{n}}", pos="below right")
    if theta:
        c.path([(0, 0), (0.95, 0)], color="muted", width=style.CTRL, dash="dashed")
        c.angle((0, 0), nvec, (1, 0), r=16, label=r"\theta")
        c.path([(-0.25, -shadow), (-0.25, shadow)], color="ink", width=style.CTRL, dash="dashed")
        c.helper(tip, (-0.25, shadow))
        c.helper(-tip, (-0.25, -shadow))
        c.brace((-0.45, -shadow), (-0.45, shadow), r"A\cos\theta")
    else:
        c.brace((-0.25, -half), (-0.25, half), r"A")
    c.label((1.95, 1.25), r"\mathbf{v}", pos="above")
    c.text((0, -1.6), f"{n} lines through the loop", pos="center", color="mutedtext")


@figure("e1-03-water-loop", size=(FULL, 2.4), panels=2, alt=ALT)
def water(a, b):
    panel(a, 0.0, N0)
    a.caption = "the loop faces the flow"
    panel(b, THETA, N1)
    b.caption = "the loop is tilted"
