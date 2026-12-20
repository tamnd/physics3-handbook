"""M2, Chapter 5, fig:chn-opening. Five nuts on a stretched cord in a long exposure, while the cord shakes in its
third mode. Mode 3 of N = 5 has u_j = sin(j pi/2) = 1, 0, -1, 0, 1 (eq:chn-sine-shape), so the nuts 2 and 4 stay at
rest, and the blurs of the others reach the dashed sine curve +-A sin(3 pi x/L) that crosses the cord at x = 2a and
4a. The cord is drawn at one instant of the largest swing, straight from nut to nut."""

import math

import numpy as np

from _m2_05 import post, shape
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A drawing of a cord stretched between two posts, with five nuts tied on it at equal spacing. Each nut leaves "
       "a vertical blur. Nuts 1, 3 and 5 make long blurs, nut 3 the other way from nuts 1 and 5 at the instant "
       "shown, and nuts 2 and 4 make almost none. A dashed sine curve and its mirror image pass through the ends of "
       "the blurs and cross the cord at nuts 2 and 4.")

N, A = 5, 1.0
SX = 1.5      # one spacing in the units of the drawing


@figure("m2-05-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    L = (N + 1) * SX
    c.view(-0.6, L + 0.6, -1.5, 1.45)
    xs = np.linspace(0, L, 181)
    env = A * np.sin(3 * math.pi * xs / L)
    c.path(np.stack([xs, env], axis=1), color="muted", width=style.CONSTR, dash="dashed")
    c.path(np.stack([xs, -env], axis=1), color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0, 0), (L, 0)], color="muted", width=style.CONSTR, dash="dotted")
    u = shape(3, N)
    for j in range(1, N + 1):
        x, d = j * SX, A * abs(u[j - 1])
        if d > 0.05:
            c.path([(x - 0.09, -d), (x + 0.09, -d), (x + 0.09, d), (x - 0.09, d)], color=None, closed=True,
                   fill=tint("muted", 0.7))
    pts = [(0, 0)] + [(j * SX, A * u[j - 1]) for j in range(1, N + 1)] + [(L, 0)]
    c.path(pts, color="ink", width=0.7)
    for j in range(1, N + 1):
        ph.ball(c, (j * SX, A * u[j - 1]), 0.11)
        c.label((j * SX, -1.2), str(j), pos="center", size="footnotesize")
    post(c, 0, -1.4, 0.5)
    post(c, L, -1.4, 0.5)
