"""E3, Chapter 1, fig:lit-shadows. The shadow of a ball with a point source and with a wide source.

A ball of radius 0.5 at x = 3 between a source at x = 0 and a screen at x = 6 (units of the drawing). (a) A point
source: the two tangent rays bound a sharp shadow, 1.01 units high on each side of the axis (asserted). (b) A source
1.2 units tall: the tangents from the top and the bottom of the source to the ball bound the umbra, where no part of the
source is seen, and the penumbra, where part of it is seen. The umbra is narrower and the penumbra wider than the
shadow of the point source.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

BALL, R, XS = np.array([3.0, 0.0]), 0.5, 6.0


def tangent(p, upper=True):
    """The tangent line from the point p to the ball that touches its upper (or lower) side: the point of contact."""
    p = np.asarray(p, float)
    d = BALL - p
    dist = math.hypot(*d)
    base = math.atan2(d[1], d[0])
    out = []
    for s in (1, -1):
        ang = base + s * math.asin(R / dist)
        u = np.array([math.cos(ang), math.sin(ang)])
        t = math.sqrt(dist * dist - R * R)
        out.append(p + t * u)
    return max(out, key=lambda q: q[1]) if upper else min(out, key=lambda q: q[1])


def on_screen(p, q):
    """Where the line from p through q meets the screen x = XS."""
    return p + (q - p) * (XS - p[0]) / (q[0] - p[0])


Y_POINT = on_screen(np.zeros(2), tangent((0, 0)))[1]
assert round(Y_POINT, 2) == 1.01
TOP, BOT = np.array([0.0, 0.6]), np.array([0.0, -0.6])
UMB = on_screen(TOP, tangent(TOP, True))[1]           # the upper edge of the umbra
PEN = on_screen(BOT, tangent(BOT, True))[1]           # the upper edge of the penumbra
assert UMB < Y_POINT < PEN

ALT = ("(a) A point of light on the left, a ball in the middle and a screen on the right. Two straight lines from the "
       "point graze the top and the bottom of the ball and bound a dark shadow with sharp edges on the screen. (b) The "
       "same ball lit by a tall source. Lines from the top and the bottom of the source graze the ball. On the screen "
       "they mark a dark central umbra and, above and below it, a lighter penumbra that fades out.")


def scene(c):
    c.view(-0.6, 7.0, -2.1, 2.1)
    c.circle(BALL, R, color="ink", fill="light")
    c.segment((XS, -2.0), (XS, 2.0), width=1.2)


@figure("e3-01-shadows", size=(FULL, 2.0), panels=2, alt=ALT)
def shadows(a, b):
    scene(a)
    a.point((0.0, 0.0), r=2.4, color="accent")
    for up in (True, False):
        q = tangent((0, 0), up)
        a.segment((0, 0), on_screen(np.zeros(2), q), color="accent", width=style.CONSTR)
    a.region([tangent((0, 0), True), (XS, Y_POINT), (XS, -Y_POINT), tangent((0, 0), False)], color="muted", k=0.55)
    a.segment((XS, -Y_POINT), (XS, Y_POINT), width=3.0)
    a.text((XS, 1.6), "shadow", pos="right")
    a.text((0.0, 0.0), "point source", pos="below")
    a.caption = "a point source"

    scene(b)
    b.segment(BOT, TOP, color="accent", width=2.6)
    for p, up in ((TOP, True), (BOT, False), (BOT, True), (TOP, False)):
        b.segment(p, on_screen(p, tangent(p, up)), color="accent", width=style.CONSTR)
    b.region([tangent(TOP, True), (XS, UMB), (XS, -UMB), tangent(BOT, False)], color="muted", k=0.45)
    b.region([tangent(TOP, True), (XS, UMB), (XS, PEN), tangent(BOT, True)], color="muted", k=0.8)
    b.region([tangent(BOT, False), (XS, -UMB), (XS, -PEN), tangent(TOP, False)], color="muted", k=0.8)
    b.segment((XS, -UMB), (XS, UMB), width=3.0)
    b.text((XS, 0.0), "umbra", pos="right")
    b.text((XS, (UMB + PEN) / 2), "penumbra", pos="right")
    b.text((0.0, -0.6), "wide source", pos="below")
    b.caption = "a wide source"
