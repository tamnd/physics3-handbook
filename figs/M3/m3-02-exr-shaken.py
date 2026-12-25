"""M3, Chapter 2, fig:lag-exr-shaken. The pendulum of exr:lag-shaken-pendulum: a bob on a light rod of length l
whose top is moved to and fro along a level line by a hand, with x_s = a cos(omega t) from a fixed mark. The angle
theta is measured from the vertical through the moving top."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(24)
ALT = ("A dotted level line with a fixed mark on it. A hand holds the top of a pendulum on the line, a distance x s "
       "to the right of the mark, and a double arrow along the line shows that the hand moves to and fro. A rod "
       "of length l hangs from the top to a bob, at the angle theta from a dashed vertical through the top.")


@figure("m3-02-exr-shaken", size=(0.5 * FULL, 2.3), alt=ALT)
def shaken(c):
    c.view(-0.75, 1.0, -1.25, 0.45)
    c.segment((-0.7, 0.0), (0.95, 0.0), color="muted", width=style.CTRL, dash="dotted")
    c.segment((-0.45, 0.08), (-0.45, -0.08), color="ink", width=style.CTRL)
    x0 = 0.25
    p = np.array([x0, 0.0])
    c.rounded_rect(x0 - 0.09, 0.03, x0 + 0.09, 0.2, r=0.04, color="ink", width=ph.PART, fill=k.BODY)
    c.text((x0 - 0.09, 0.115), "hand", pos="left", gap=3)   # beside the hand, clear of the arrow
    c.arrow((x0 - 0.3, 0.3), (x0 + 0.3, 0.3), color="ink", width=style.CTRL, both=True)
    ph.dimension(c, (-0.45, -0.12), (x0, -0.12), "x_\\mathrm{s}", offset=0.0)
    b = p + 0.95 * np.array([math.sin(TH), -math.cos(TH)])
    c.segment(p, p + (0, -1.05), color="muted", width=style.CTRL, dash="dashed")
    c.segment(p, b, color="ink", width=ph.PART)
    c.point(p, r=1.6)
    c.angle(p, p + (0, -1), b, r"\theta", r=30)
    c.label((p + b) / 2, "l", pos="right", gap=4)
    ph.ball(c, b, 0.07)
