"""M1, Chapter 8, fig:right-hand-rule. The direction of the angular velocity. (a) A disc turns counterclockwise when
you look down on it from above: omega points up along the axis. (b) The same disc turns clockwise seen from above:
omega points down. The curled fingers of the right hand follow the turn, and the thumb gives omega."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("Two discs in perspective on vertical axes. (a) The disc turns counterclockwise seen from above, and the arrow "
       "omega on the axis points up. (b) The disc turns clockwise seen from above, and omega points down. A note says: "
       "with the right hand, the fingers curl with the turn and the thumb points along omega.")


def ellipse(cx, cy, a, b, t0=0.0, t1=360.0, n=80):
    return [(cx + a * math.cos(math.radians(t0 + (t1 - t0) * i / n)),
             cy + b * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]


def disc(c, cx, up, label):
    a, b = 1.0, 0.32
    c.segment((cx, -1.3), (cx, 0.0), color="muted", width=style.CTRL, dash="dashed")
    c.polygon(ellipse(cx, 0.0, a, b), fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    c.path(ellipse(cx, -0.1, a, b, 180, 360), color="ink", width=style.VECTOR)
    c.segment((cx - a, 0.0), (cx - a, -0.1), color="ink", width=style.VECTOR)
    c.segment((cx + a, 0.0), (cx + a, -0.1), color="ink", width=style.VECTOR)
    # the turn, drawn on a larger ellipse round the front of the disc
    if up:
        pts = ellipse(cx, 0.0, 1.35, 0.5, 200, 340)
    else:
        pts = ellipse(cx, 0.0, 1.35, 0.5, 340, 200)
    c.path(pts, color="accent", width=style.CURVE, arrow="->")
    if up:
        c.arrow((cx, 0.0), (cx, 1.5), color="accent", width=style.CURVE, label=r"\boldsymbol{\omega}", pos="right")
    else:
        c.segment((cx, 0.0), (cx, -0.1), color="muted", width=style.CTRL, dash="dashed")
        c.arrow((cx, -0.42), (cx, -1.9), color="accent", width=style.CURVE, label=r"\boldsymbol{\omega}",
                pos="right")
        c.segment((cx, 0.0), (cx, 0.8), color="muted", width=style.CTRL, dash="dashed")
    if up:
        c.segment((cx, -0.42), (cx, -1.3), color="muted", width=style.CTRL, dash="dashed")
    c.text((cx - 1.5, 1.6), label, pos="right")


@figure("m1-08-right-hand-rule", size=(WIDE, 2.5), alt=ALT)
def rhr(c):
    disc(c, 0.0, True, "(a)")
    disc(c, 3.4, False, "(b)")
    c.text((1.7, -2.3), "right hand: fingers with the turn, thumb along $\\boldsymbol{\\omega}$",
           pos="center")
