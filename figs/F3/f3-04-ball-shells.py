"""F3, Chapter 4, fig:mul-ball-shells. A ball as nested shells, and the fraction of its mass inside the radius r.

(a) A ball of radius R = 1 with the corner x, y, z > 0 cut away (the camera of chapter 1, which looks into that corner),
so that the three cut faces, quarter discs in the planes x = 0, y = 0 and z = 0, show 4 shells of the thickness R/4
in two greys; the outer surface is shaded lighter toward the upper left. The shell from r = 0.5R to 0.75R is in the
accent; its volume (4 pi/3)(0.75^3 - 0.5^3) R^3 = 1.244 R^3 is close to 4 pi r^2 dr at the middle radius
0.625R, 1.227 R^3 (asserted), and the shells add up to the volume of the ball 4 pi R^3/3 (asserted by Gauss-Legendre
quadrature of 4 pi r^2 dr). (b) For a uniform ball the mass inside r is the fraction (r/R)^3 of the whole. It
reaches 1/2 at r/R = 2^(-1/3) = 0.794 (asserted), so half of the mass is outside 0.79 R; the dashed lines mark the
half and this radius.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

N, KA = 4, 2                                        # the shells, and the one of the accent (from 0.5R to 0.75R)
XG, WG = np.polynomial.legendre.leggauss(6)
RS, WR = (XG + 1) / 2, WG / 2
assert abs(float(np.sum(WR * 4 * math.pi * RS ** 2)) - 4 * math.pi / 3) < 1e-12
R0, R1 = KA / N, (KA + 1) / N
SHELL = 4 * math.pi / 3 * (R1 ** 3 - R0 ** 3)
assert round(SHELL, 3) == 1.244 and round(4 * math.pi * ((R0 + R1) / 2) ** 2 * (R1 - R0), 3) == 1.227
HALF = 0.5 ** (1 / 3)
assert round(HALF, 4) == 0.7937 and round(HALF, 3) == 0.794 and round(HALF, 2) == 0.79

ALT = ("Two panels. (a) A ball with one corner cut away, like an orange with a wedge removed, so that three flat "
       "quarter discs meet at the centre. Each cut face shows four rings, the cuts through nested shells, in two "
       "alternating greys. The third shell from the centre is in the accent colour on all three faces. A line "
       "from the centre to its inner edge is labelled r, its width d r, and a note below the ball reads volume 4 pi "
       "r squared d r. (b) A graph of the fraction of the mass inside r against r over R, both from 0 to 1: the "
       "curve r over R cubed rises slowly, then steeply. A dashed horizontal line at one half meets the curve at "
       "0.79, and a dashed vertical line goes down from there. A note reads half the mass outside 0.79 R.")


def face(f, r0, r1, n=30):
    """The quarter ring r0..r1 on a cut face; f maps (radius, angle) to a point of space."""
    a = np.linspace(0, math.pi / 2, n)
    return [f(r1, t) for t in a] + [f(r0, t) for t in a[::-1]]


@figure("f3-04-ball-shells", size=(FULL, 2.45), panels=2, ratios=(1.0, 1.05), share=False, view=(35, 22), alt=ALT)
def ball_shells(a, b):
    for i in range(10):                              # the outer surface, lit from the upper left
        d = 0.06 * i
        a.circle((-0.55 * d, 0.83 * d), 1.0 - d, color=None, fill=tint("muted", 0.7 + 0.025 * i), layer=0)
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, layer=0)
    walls = (lambda r, t: (0, r * math.cos(t), r * math.sin(t)),     # x = 0, on the right
             lambda r, t: (r * math.cos(t), 0, r * math.sin(t)),     # y = 0, on the left
             lambda r, t: (r * math.cos(t), r * math.sin(t), 0))     # z = 0, the floor, nearest the eye
    for f in walls:
        for k in range(N):
            fill = tint("accent", 0.5) if k == KA else tint("muted", 0.95 if k % 2 == 0 else 0.86)
            a.path(face(f, k / N, (k + 1) / N), color="muted", width=style.CONSTR, closed=True, fill=fill, layer=1)
        a.path(face(f, 0, 1), color="ink", width=style.CTRL, closed=True, layer=1)
    for f in walls:
        for r in (R0, R1):
            a.path([f(r, t) for t in np.linspace(0, math.pi / 2, 30)], color="accent", width=style.CTRL, layer=1)
    t = math.radians(75)
    a.segment((0, 0, 0), walls[0](R0, t), color="ink", width=style.CTRL)
    a.label(walls[0](0.75 * R0, t), "r", pos="right", gap=1.5)   # between the inner arc and the accent band
    a.label(walls[0]((R0 + R1) / 2, t), "\\mathrm{d}r", pos="center")
    foot = a.P(walls[2]((R0 + R1) / 2, math.radians(45)))
    a.construction(foot, (foot[0], -1.12))
    a.text((foot[0], -1.12), "volume $4\\pi r^2\\,\\mathrm{d}r$", pos="below")
    a.caption = "shells"

    g = ph.Frame(b, (0, 1), (0, 1), box=(0, 0, 2.3, 1.75))
    g.axes("r/R", "M(r)/M", xticks=[0, 0.5, HALF, 1], xticklabels=["0", "0.5", "0.79", "1"], yticks=[0, 0.5, 1],
           grid=False)
    g.curve(lambda x: x ** 3, color="ink")
    b.segment(g(0, 0.5), g(HALF, 0.5), color="muted", width=style.CTRL, dash="dashed")
    b.segment(g(HALF, 0.5), g(HALF, 0), color="muted", width=style.CTRL, dash="dashed")
    b.text(g(0.04, 0.84), "half the mass outside $0.79R$", pos="right")
    b.caption = "the mass inside $r$"
