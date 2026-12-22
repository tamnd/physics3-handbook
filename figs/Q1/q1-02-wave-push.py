"""Q1, Chapter 2, fig:fst-wave-push. A pulse of light with the momentum p falls on a black plate, which absorbs it
and takes p, and on a mirror, which reflects it and takes 2p. A sketch, not to scale."""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Left: a pulse of light, drawn as a short wave train with an arrow p, moves to the right toward a "
       "black plate; after it is absorbed, the plate moves to the right with an arrow p. Right: the same pulse moves"
       " toward a mirror; after it is reflected, the pulse moves to the left with an arrow p pointing left, and the "
       "mirror moves to the right with an arrow 2 p.")

XP = 2.3                         # the front face of the plate or mirror


def pulse(c, x0: float, y: float, length: float = 1.2):
    pts = []
    for k in range(121):
        s = k / 120
        env = math.sin(math.pi * s) ** 2
        pts.append((x0 + length * s, y + 0.18 * env * math.sin(2 * math.pi * 5 * s)))
    c.path(pts, color="series1", width=style.VECTOR)


def plate(c, y: float, x: float = XP, mirror: bool = False):
    if mirror:
        c.polygon([(x, y - 0.45), (x + 0.16, y - 0.45), (x + 0.16, y + 0.45), (x, y + 0.45)], color="ink",
                  fill="#E5E7EB", width=style.VECTOR)
        for k in range(6):
            yy = y - 0.4 + 0.16 * k
            c.segment((x + 0.16, yy), (x + 0.28, yy + 0.1), color="ink", width=style.CTRL)
    else:
        c.polygon([(x, y - 0.45), (x + 0.16, y - 0.45), (x + 0.16, y + 0.45), (x, y + 0.45)], color="ink",
                  fill="ink", width=style.VECTOR)


def panel(c, mirror: bool):
    y1, y2 = 1.5, 0.0
    c.text((-0.1, y1 + 0.6), "before", pos="right", size="footnotesize")
    pulse(c, 0.3, y1)
    c.arrow((0.6, y1 + 0.35), (1.2, y1 + 0.35), color="series1", label=r"p", pos="right")
    plate(c, y1, mirror=mirror)
    c.text((-0.1, y2 + 0.6), "after", pos="right", size="footnotesize")
    plate(c, y2, x=XP + 0.15, mirror=mirror)
    if mirror:
        pulse(c, 0.3, y2)
        c.arrow((1.2, y2 + 0.35), (0.6, y2 + 0.35), color="series1", label=r"p", pos="left")
        c.arrow((XP + 0.5, y2), (XP + 1.5, y2), color="series5", width=style.CURVE, label=r"2p", pos="right")
    else:
        c.arrow((XP + 0.5, y2), (XP + 1.0, y2), color="series5", width=style.CURVE, label=r"p", pos="right")


@figure("q1-02-wave-push", size=(FULL, 2.0), panels=2, alt=ALT)
def wave_push(a, b):
    panel(a, mirror=False)
    a.caption = "a black plate absorbs"
    panel(b, mirror=True)
    b.caption = "a mirror reflects"
