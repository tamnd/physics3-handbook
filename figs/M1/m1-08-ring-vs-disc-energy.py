"""M1, Chapter 8, fig:ring-vs-disc-energy. A ring and a disc of the same mass M and radius R turn at the same angular
speed omega. All the mass of the ring moves at the rim speed omega R; most of the mass of the disc moves slower. The
kinetic energy of turning is K = I omega^2 / 2: M R^2 omega^2 / 2 for the ring and half of that for the disc."""

import math

from _m1_08 import axis_dot, turn_arrow

from phb.figlib import WIDE, figure, style, tint

ALT = ("A ring and a disc of the same size side by side, both turning counterclockwise at the same rate. On the ring "
       "all the velocity arrows have the rim length; on the disc the arrows are shorter toward the centre. To the "
       "right, two bars compare their kinetic energies of turning: the bar of the disc is half as tall as the bar of "
       "the ring.")

R = 1.0
K = 0.5


def arrows(c, o, radii):
    for k in range(6):
        a = math.radians(30 + 60 * k)
        for r in radii:
            p = (o[0] + r * math.cos(a), o[1] + r * math.sin(a))
            c.arrow(p, (p[0] - K * r * math.sin(a), p[1] + K * r * math.cos(a)), color="accent", width=style.CTRL)


@figure("m1-08-ring-vs-disc-energy", size=(WIDE, 1.9), alt=ALT)
def energy(c):
    o1, o2 = (0.0, 0.0), (2.9, 0.0)
    c.circle(o1, R, color="ink", width=style.CURVE + 0.8)
    arrows(c, o1, [R])
    axis_dot(c, o1)
    c.text((o1[0], -R - 0.45), "ring", pos="below")
    c.circle(o2, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    arrows(c, o2, [0.35, 0.7, R])
    axis_dot(c, o2)
    c.text((o2[0], -R - 0.45), "disc", pos="below")
    for o in (o1, o2):
        turn_arrow(c, o, R + 0.4, 100, 150, color="ink", width=style.CTRL)
    x0, y0, H, w = 5.0, -1.2, 2.2, 0.45
    c.segment((x0 - 0.15, y0), (x0 + 1.35, y0), color="ink", width=style.AXIS)
    for i, (name, v, lab) in enumerate((("ring", 1.0, r"\tfrac12 MR^2\omega^2"), ("disc", 0.5, r"\tfrac14 MR^2\omega^2"))):
        x = x0 + i * 0.75
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + H * v), (x, y0 + H * v)], fill=tint("accent", 0.5),
                  color="ink", width=style.CTRL)
        c.label((x + w / 2, y0 + H * v), lab, pos="above", size="footnotesize")
        c.text((x + w / 2, y0), name, pos="below", size="footnotesize")
    c.label((x0 - 0.2, y0 + 0.5 * H), "K", pos="left")
