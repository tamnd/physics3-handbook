"""M3, Chapter 2, fig:lag-exr-cylinder. A solid cylinder of radius r rolling without slipping inside a fixed pipe of
radius R, seen along the axes; its axis is at the angle theta from the lowest point on the dashed circle of radius
R - r. Drawn with R = 4 r, as in exr:lag-cylinder-pipe."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RP, RC = 1.0, 0.25
TH = math.radians(35)
ALT = ("A large circle, the pipe of radius R, and inside it a small disc of radius r that touches it low on the "
       "right. A dashed circle of radius R minus r runs through the centre of the disc. A line from the centre of "
       "the pipe to the centre of the disc makes the angle theta with a dashed vertical line down.")


@figure("m3-02-exr-cylinder", size=(0.45 * FULL, 2.3), alt=ALT)
def cylinder(c):
    c.view(-1.2, 1.2, -1.2, 1.2)
    o = np.array([0.0, 0.0])
    c.circle(o, RP + 0.05, color=None, fill=k.BODY)
    c.circle(o, RP, color="ink", width=ph.PART, fill="white")
    c.circle(o, RP - RC, color="muted", width=style.CTRL, dash="dashed")
    p = (RP - RC) * np.array([math.sin(TH), -math.cos(TH)])
    c.circle(p, RC, color=None, fill=k.BODY)
    c.circle(p, RC, color="ink", width=ph.PART)
    c.point(p, r=1.4)
    c.point(o, r=1.4)
    c.segment(o, (0, -RP), color="muted", width=style.CTRL, dash="dashed")
    c.segment(o, p, color="ink", width=style.VECTOR)
    c.angle(o, (0, -1), p, r"\theta", r=20)
    q = p + RC * np.array([math.cos(math.radians(30)), math.sin(math.radians(30))])
    c.segment(p, q, color="ink", width=style.CONSTR)
    c.label((p + q) / 2, "r", pos="above", gap=2)
    s = RP * np.array([math.cos(math.radians(135)), math.sin(math.radians(135))])
    c.segment(o, s, color="ink", width=style.CONSTR)
    c.label((o + s) / 2, "R", pos="above right", gap=2)
