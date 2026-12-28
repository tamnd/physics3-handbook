"""M3, Chapter 1, fig:cns-scissor. The scissor lift of ex:cns-scissor-lift with N = 3 stages of bars of length L,
drawn at ALPHA = 30 degrees (the example takes 15 and 45). Each stage is an X of two bars pinned at their middles;
the base has a fixed pin on the left and a roller on the right, which the ram pushes toward the pin with F. The
platform carries the load mg. A virtual change of the angle moves the roller by delta w and the platform by delta h; the
dotted arrows show them for an angle that grows."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, L, ALPHA = 3, 1.0, math.radians(30)
W_ = L * math.cos(ALPHA)
H1 = L * math.sin(ALPHA)

ALT = ("A lift of three stages of crossed bars, each stage like the letter X, standing on the ground. The lowest "
       "left foot is on a fixed pin, the lowest right foot on a small roller. A plank on top carries a load, with "
       "an arrow m g down. An arrow F at the roller points left, toward the pin. The angle alpha is marked between "
       "the ground and the lowest bar at the pin. A dimension on the right gives the height h of the platform, "
       "and one below gives the distance w between the feet. A dotted arrow at the roller points left, marked "
       "delta w, and a dotted arrow on the platform points up, marked delta h.")


@figure("m3-01-scissor", size=(0.8 * FULL, 2.6), alt=ALT)
def scissor(c):
    c.view(-0.85, 1.75, -0.5, 2.1)
    ph.ground(c, -0.6, 1.4, 0.0)
    ys = [k * H1 for k in range(N + 1)]
    for k in range(N):
        c.segment((0, ys[k]), (W_, ys[k + 1]), color="ink", width=2.0)
        c.segment((W_, ys[k]), (0, ys[k + 1]), color="ink", width=2.0)
        c.point((W_ / 2, (ys[k] + ys[k + 1]) / 2), color="ink", r=1.8, hollow=True)
    for k in range(1, N):
        for x in (0, W_):
            c.point((x, ys[k]), color="ink", r=1.8, hollow=True)
    # base: a pin on the left, a roller on the right
    c.path([(0, 0), (-0.07, -0.0), (0.07, -0.0)], color="ink", width=ph.PART)
    c.point((0, 0.0), color="ink", r=2.2, hollow=True)
    c.circle((W_, 0.045), 0.045, color="ink", width=ph.PART)
    # platform
    top = ys[-1]
    ph.block(c, (W_ / 2, top + 0.05), W_ + 0.35, 0.1)
    c.point((0, top), color="ink", r=1.8, hollow=True)
    c.circle((W_, top - 0.03), 0.03, color="ink", width=ph.PART)
    ph.block(c, (W_ / 2, top + 0.25), 0.36, 0.3)
    ph.force(c, (W_ / 2 + 0.3, top + 0.55), (0, -0.4))
    c.label((W_ / 2 + 0.3, top + 0.5), "mg", pos="right", gap=3, color="accent")
    ph.force(c, (W_ + 0.42, 0.06), (-0.35, 0), "F", pos="above")
    c.arrow((W_ + 0.05, -0.17), (W_ - 0.3, -0.17), color="ink", width=style.VECTOR, dash="dotted")
    c.label((W_ - 0.3, -0.17), r"\delta w", pos="left", gap=2)
    c.arrow((-0.3, top + 0.1), (-0.3, top + 0.45), color="ink", width=style.VECTOR, dash="dotted")
    c.label((-0.3, top + 0.45), r"\delta h", pos="left", gap=2)
    c.angle((0, 0), (1, 0), (W_, H1), r"\alpha", r=18)
    ph.dimension(c, (W_ + 0.35, 0), (W_ + 0.35, top), "h", offset=-0.15)
    ph.dimension(c, (0, 0), (W_, 0), "w", offset=-0.38)
