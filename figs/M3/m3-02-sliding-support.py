"""M3, Chapter 2, fig:lag-sliding-support. The pendulum of ex:lag-sliding-support: a bob m on a light rod of length
l from a block M that slides on a smooth rail, with the coordinates x and theta. The centre of mass of block and bob,
with the block taken as a point at the top of the rod, lies on the rod at l M/(M + m) from the bob: 0.32 m of the
0.40 m for M = 2.0 kg and m = 0.50 kg. It is drawn to that scale."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, MB, LR = 2.0, 0.50, 0.40
TH = math.radians(28)
FRAC = M / (M + MB)                  # the share of the rod from the bob to the centre of mass
assert abs(FRAC * LR - 0.32) < 1e-12
ALT = ("A block M rides under a horizontal rail. A rod of length l hangs from its bottom to a bob m, at the angle "
       "theta from a dashed vertical. The position x of the block is marked from a fixed mark on the rail. A "
       "centre-of-mass sign sits on the rod, a fifth of the way from the block to the bob, with a dotted vertical "
       "line through it.")


@figure("m3-02-sliding-support", size=(0.6 * FULL, 2.4), alt=ALT)
def sliding(c):
    c.view(-1.05, 1.45, -1.6, 0.35)
    ph.ceiling(c, -1.0, 1.4, 0.0)          # the rail, with the block riding under it
    x0 = 0.25
    ph.block(c, (x0, -0.17), 0.5, 0.3, label="M")
    p = np.array([x0, -0.32])
    b = p + 1.1 * np.array([math.sin(TH), -math.cos(TH)])
    c.segment(p, p + (0, -1.2), color="muted", width=style.CTRL, dash="dashed")
    c.segment(p, b, color="ink", width=ph.PART)
    c.point(p, r=1.4)
    c.angle(p, p + (0, -1), b, None, r=40)
    # the label sits between the dotted vertical of the centre of mass and the rod, clear of both
    c.label(p + 0.53 * np.array([math.sin(math.radians(21)), -math.cos(math.radians(21))]), r"\theta", pos="center")
    c.label((p + b) / 2 + (0.1, 0.05), "l", pos="right", gap=2)
    ph.ball(c, b, 0.09)
    c.label(b, "m", pos="right", gap=7)
    cm = b + FRAC * (p - b)
    c.segment(cm + (0, 0.1), cm + (0, -0.8), color="muted", width=style.CONSTR, dash="dotted")
    ph.cm_mark(c, cm, r=0.045)
    c.segment((-0.9, 0.0), (-0.9, -0.78), color="ink", width=style.CTRL)
    ph.dimension(c, (-0.9, -0.7), (x0, -0.7), "x", offset=0.0)
