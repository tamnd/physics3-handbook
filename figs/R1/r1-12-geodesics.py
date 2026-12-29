"""R1, Chapter 12, fig:eqv-geodesics. Paths that start parallel and meet, not to scale.

(a) Two balls let go from rest side by side above the Earth fall along lines to its centre, so the gap between them
shrinks in proportion to their distance from the centre. Dots at equal steps of time: the drop from the start grows
as 0, 1, 4, 9 times the first one. The Earth is drawn small, so that the lines meet in the picture; for balls 1 m
apart that fall 20 m the gap shrinks by 3.1e-6 m (exr:eqv-ball-pair).
(b) A sphere seen from a little above its equator (TILT = 18 degrees, orthographic). Two travellers start on the
equator, 30 degrees of longitude apart, and go due north. Their paths start parallel, neither turns, and they meet
at the pole.
"""

import math

from phb.figlib import FULL, figure, style

R_E, GAP_START, Y_START = 6.371e6, 1.0, 20.0
assert round(GAP_START * Y_START / R_E, 7) == 3.1e-6

RB, YS, XS, DROP = 0.75, 2.35, 0.42, 0.12     # (a): the Earth, the start of the balls and the first drop
STEPS = [DROP * k * k for k in range(4)]
assert YS - STEPS[-1] > RB + 0.25


def ball(side: float, drop: float):
    """A point at the distance drop below the start, on the line from (side XS, YS) to the centre."""
    d = math.hypot(XS, YS)
    k = (d - drop) / d
    return (side * XS * k, YS * k)


RS, TILT, LON = 1.0, math.radians(18.0), math.radians(15.0)


def sphere(lon: float, lat: float):
    x = RS * math.cos(lat) * math.sin(lon)
    y = RS * (math.sin(lat) * math.cos(TILT) - math.cos(lat) * math.cos(lon) * math.sin(TILT))
    return (x, y)


ALT = ("Two drawings side by side, not to scale. The first shows the Earth as a small circle near the bottom. Above "
       "it two balls start side by side at the same height. Two dashed lines run from the balls to the centre of "
       "the Earth and meet there. Along each line three more dots show the ball at equal steps of time, with gaps "
       "that grow downward, and the two rows of dots come closer as they fall. The second shows a sphere seen from "
       "a little above its equator, drawn as a circle with the equator as a flat ellipse. Two accent paths start "
       "on the equator a short way apart, each marked with a dot, and run straight up the sphere along two lines of "
       "longitude. They curve toward each other and meet at the north pole.")


@figure("r1-12-geodesics", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def geodesics(a, b):
    a.view(-1.35, 1.35, -0.95, 2.6)
    a.circle((0.0, 0.0), RB, color="ink", width=style.VECTOR, fill="muted!20")
    a.text((0.0, -0.3), "Earth", pos="center", gap=0)
    for side in (-1, 1):
        a.path([ball(side, 0.0), (0.0, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
        for k, s in enumerate(STEPS):
            a.point(ball(side, s), r=2.4, color="accent", hollow=k > 0)
    a.point((0.0, 0.0), r=1.6, color="ink")
    a.text(ball(1, 0.0), "start", pos="right", gap=6)
    a.caption = "two balls fall"
    b.view(-1.45, 1.45, -1.2, 1.35)
    b.circle((0.0, 0.0), RS, color="ink", width=style.VECTOR)
    front = [sphere(math.radians(d), 0.0) for d in range(-90, 91, 3)]
    back = [sphere(math.radians(d), 0.0) for d in range(90, 271, 3)]
    b.path(front, color="ink", width=style.CONSTR)
    b.path(back, color="muted", width=style.GRID, dash="dotted")
    pole = sphere(0.0, math.pi / 2)
    for lon in (-LON, LON):
        pts = [sphere(lon, math.radians(d)) for d in range(0, 91, 2)]
        b.path(pts, color="accent", width=style.CURVE)
        b.point(pts[0], r=2.4, color="accent")
    b.point(pole, r=1.8, color="ink")
    b.text(pole, "pole", pos="above", gap=4)
    b.text(sphere(math.radians(60), 0.0), "equator", pos="below right", gap=3)
    b.caption = "two travellers go north"
