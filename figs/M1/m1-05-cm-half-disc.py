"""M1, Chapter 5, fig:cm-half-disc. The centre of mass of a half disc by a double integral in polar
coordinates."""

import math

from phb.figlib import HALF, figure, tint

from _m1_05 import cm_mark

ALT = ("A half disc of radius R above the x axis. A small piece of area r dr dtheta sits at distance r from the "
       "centre and angle theta. The centre of mass is on the y axis at height 4R/(3 pi), about 0.42 R.")


@figure("m1-05-cm-half-disc", size=(HALF, 1.9), alt=ALT)
def half_disc(c):
    R = 3.0
    pts = [(R * math.cos(t), R * math.sin(t)) for t in [math.pi * i / 90 for i in range(91)]]
    c.region(pts, color="accent", k=0.85, edge="accent")
    c.segment((-R - 0.3, 0), (R + 0.4, 0), color="ink", width=0.5)
    r, dr, th, dth = 2.0, 0.35, math.radians(50), math.radians(10)
    cell = ([(r * math.cos(th + dth * i / 8), r * math.sin(th + dth * i / 8)) for i in range(9)] +
            [((r + dr) * math.cos(th + dth * (8 - i) / 8), (r + dr) * math.sin(th + dth * (8 - i) / 8))
             for i in range(9)])
    c.polygon(cell, color="ink", fill=tint("accent", 0.5), width=0.6)
    c.segment((0, 0), (r * math.cos(th + dth / 2), r * math.sin(th + dth / 2)), color="muted", dash="dashed")
    c.angle((0, 0), (1, 0), (math.cos(th), math.sin(th)), label="\\theta", r=14)
    c.label(((r + dr + 0.1) * math.cos(th + dth), (r + dr + 0.1) * math.sin(th + dth)), "\\mathrm{d}A", pos="right")
    Y = 4 * R / (3 * math.pi)
    assert abs(Y / R - 0.4244) < 0.0001
    cm_mark(c, (0, Y), r=0.13)
    c.label((0, Y), "Y = 4R/(3\\pi)", pos="left", gap=5)
    c.label((R, 0), "R", pos="below")
