"""M1, Chapter 8, fig:misconception-friction-direction. The friction of the ground on three round bodies. (a) A ball that
rolls down a slope without slipping: the static friction points up the slope (eq:rolling-friction). (b) A driven wheel
of a car that speeds up: the engine turns the wheel, so the bottom of the tyre would slip back, and the static friction
of the road points forward. (c) A ball that skids on a lane with omega R < v (ex:bowling-ball): its bottom slides
forward, and the kinetic friction points back; its torque about the centre speeds up the turn."""

import math

from _m1_08 import ground, slope_ground, turn_arrow, wheel

from phb.figlib import FULL, figure, style

ALT = ("Three drawings of round bodies with the friction of the ground drawn as an arrow at the contact point. (a) A "
       "ball on a slope that falls to the right rolls down; the friction points up the slope, back up the hill. (b) "
       "A car wheel with spokes on level ground, turned clockwise by the engine, speeds up to the right; the friction "
       "points forward, to the right. (c) A ball on level ground moves to the right fast and turns slowly; the "
       "friction points back, to the left.")

R = 0.55


@figure("m1-08-misconception-friction-direction", size=(FULL, 1.6), alt=ALT)
def friction(c):
    t = math.radians(20)
    top, bot = (-0.4, 1.2), (-0.4 + 2.8 * math.cos(t), 1.2 - 2.8 * math.sin(t))
    slope_ground(c, top, bot)
    ux, uy = math.cos(t), -math.sin(t)
    p = (top[0] + 1.3 * ux, top[1] + 1.3 * uy)
    o = (p[0] - R * uy, p[1] + R * ux)
    wheel(c, o, R, kind="ball")
    turn_arrow(c, o, R + 0.15, 130, 60, color="ink", width=style.VECTOR)
    c.arrow(o, (o[0] + 0.5 * ux, o[1] + 0.5 * uy), color="ink", width=style.VECTOR, label=r"\mathbf{a}",
            pos="above right")
    c.arrow(p, (p[0] - 0.55 * ux, p[1] - 0.55 * uy), color="accent", width=style.CURVE, label=r"\mathbf{F}_f",
            pos="below left")
    c.text((-0.5, 2.1), "(a)", pos="right")
    o = (3.9, R)
    ground(c, 2.9, 4.9)
    c.circle(o, R, color="ink", width=style.CURVE, fill="white")
    wheel(c, o, 0.62 * R, kind="disc", spokes=5)
    turn_arrow(c, o, R + 0.15, 130, 60, color="ink", width=style.VECTOR)
    c.arrow((o[0], o[1] + R + 0.45), (o[0] + 0.5, o[1] + R + 0.45), color="ink", width=style.VECTOR,
            label=r"\mathbf{a}", pos="right")
    c.arrow((o[0], 0), (o[0] + 0.6, 0), color="accent", width=style.CURVE, label=r"\mathbf{F}_f", pos="below", at=0.45)
    c.text((2.9, 2.1), "(b)", pos="right")
    o = (6.6, R)
    ground(c, 5.6, 7.7)
    wheel(c, o, R, kind="ball")
    c.arrow((o[0], o[1]), (o[0] + 0.8, o[1]), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="right")
    turn_arrow(c, o, R + 0.15, 110, 80, color="ink", width=style.VECTOR, label=r"\omega", pos="above", at=0.5)
    c.arrow((o[0], 0), (o[0] - 0.6, 0), color="accent", width=style.CURVE, label=r"\mathbf{F}_f", pos="below")
    c.text((5.6, 2.1), "(c)", pos="right")
