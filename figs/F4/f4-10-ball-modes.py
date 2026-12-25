"""F4, Chapter 10, fig:bsl-ball-modes. The pressure in a cut through a ball of air for three modes of eq:bsl-ball.

The pressure is j_l(z r/a) P_l(cos theta), with theta from the vertical axis of the cut. (a) l = 1, z = 2.0816: the
upper half above the mean (accent), the lower half below (grey), split by the plane through the centre. (b) l = 2,
z = 3.3421: P_2 = (3 cos^2 theta - 1)/2 is zero on the cones theta = 54.74 deg and 125.26 deg, which cut the disc into
an upper and a lower cap (accent) and a band round the middle (grey); j_2 has no zero inside, since its first zero is
at 5.76. (c) l = 0, z = 4.4934: a disc of radius pi/4.4934 = 0.699 (accent) inside a ring (grey). The surfaces of mean
pressure are thin lines.
"""

import math

import numpy as np
from _f4_10b import dzero, sj

from phb.figlib import FULL, figure, style, tint

CONE = math.degrees(math.acos(1 / math.sqrt(3)))
NODE = math.pi / dzero(0, 1)
assert round(CONE, 2) == 54.74 and round(NODE, 3) == 0.699
assert sj(2, dzero(2, 1)) > 0 and sj(1, dzero(1, 1)) > 0

PLUS, MINUS = tint("accent", 0.45), tint("ink", 0.8)

ALT = ("Three discs, each a cut through a ball of air, shaded where the pressure is above the mean and grey where it "
       "is below. (a) The upper half is shaded and the lower half grey, split by a horizontal line. (b) Two lines "
       "cross at the centre, each 54.7 degrees from the vertical; the caps above and below are shaded and the "
       "wedges to the left and right are grey. (c) A shaded disc of 0.7 times the radius sits inside a grey ring.")


def sector(a0, a1, r0=0.0, r1=1.0, n=60):
    t = np.radians(np.linspace(a0, a1, n))
    outer = np.stack([r1 * np.cos(t), r1 * np.sin(t)], axis=1)
    inner = np.stack([r0 * np.cos(t[::-1]), r0 * np.sin(t[::-1])], axis=1) if r0 > 0 else np.zeros((1, 2))
    return np.vstack([outer, inner])


def ball(c):
    c.view(-1.15, 1.15, -1.15, 1.15)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    c.point((0, 0), color="ink", r=1.2)


@figure("f4-10-ball-modes", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def ball_modes(a, b, d):
    a.path(sector(0, 180), color=None, fill=PLUS, closed=True)
    a.path(sector(180, 360), color=None, fill=MINUS, closed=True)
    a.path([(-1, 0), (1, 0)], color="ink", width=style.CTRL)
    ball(a)
    a.caption = "sloshing"

    up, side = 90 - CONE, 90 + CONE
    b.path(sector(up, side), color=None, fill=PLUS, closed=True)
    b.path(sector(180 + up, 180 + side), color=None, fill=PLUS, closed=True)
    b.path(sector(side, 180 + up), color=None, fill=MINUS, closed=True)
    b.path(sector(-up, up), color=None, fill=MINUS, closed=True)
    for t in (up, side):
        r = math.radians(t)
        b.path([(-math.cos(r), -math.sin(r)), (math.cos(r), math.sin(r))], color="ink", width=style.CTRL)
    ball(b)
    b.caption = "two cones"

    d.path(sector(0, 360, NODE, 1.0, 144), color=None, fill=MINUS, closed=True)
    d.circle((0, 0), NODE, color="ink", width=style.CTRL, fill=PLUS)
    ball(d)
    d.path([(0, 0), (NODE, 0)], color="ink", width=style.CONSTR)
    d.label((0.4 * NODE, 0), "0.699\\,a", pos="above", size="small", gap=1.5)
    d.caption = "breathing"
