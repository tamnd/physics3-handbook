"""E1, Chapter 1, fig:chg-induction. Charging by induction in four steps (the moving figure induction-can).

A negative rod near a metal sphere on an insulating stand. The ground wire has a switch. (a) Rod near: four free electrons gather on the far side
and leave four plus signs on the near side. (b) A wire from the far side to the ground, switch closed: the four electrons leave. (c)
The switch is opened with the rod still near: the four plus signs stay on the near side. (d) The rod is taken away: the
four plus signs spread over the sphere. The rod keeps its six minus signs in all four panels.
"""

import math

from _e1_01 import NEG, ground, rod, sign, sphere

from phb.figlib import FULL, figure, style

R = 0.75
N = 4          # the electrons pushed to the far side, and the plus signs left behind
NROD = 6
YG = -1.45     # the top of the ground symbol


def arc_pts(n, r, a0, a1):
    return [(r * math.cos(math.radians(a0 + (a1 - a0) * (k + 0.5) / n)),
             r * math.sin(math.radians(a0 + (a1 - a0) * (k + 0.5) / n))) for k in range(n)]


NEAR = arc_pts(N, 0.74 * R, 125, 235)
FAR = arc_pts(N, 0.74 * R, -55, 55)
ALL = arc_pts(N, 0.74 * R, 45, 405)


def wire_to_ground(c, closed):
    """A wire from the far side of the sphere to the ground, through a switch."""
    c.segment((R, 0), (1.0, 0), color="ink", width=style.VECTOR)
    c.point((1.0, 0), r=1.3)
    c.point((1.35, 0), r=1.3)
    c.segment((1.0, 0), (1.35, 0) if closed else (1.29, 0.24), color="ink", width=style.VECTOR)
    c.path([(1.35, 0), (1.35, YG)], color="ink", width=style.VECTOR)
    ground(c, (1.35, YG))


def stage(c, rod_on=True, plus=NEAR, minus=FAR, wire=False, flow=False):
    sphere(c, (0, 0), R, stand=0.85)
    if rod_on:
        rod(c, -2.7, -0.2, -1.05, 0.2, -1, n=NROD)
    c.path([(-2.75, 0.9), (1.95, YG - 0.3)], color=None)     # the same frame in each panel
    for p in plus:
        sign(c, p, 1)
    for p in minus:
        sign(c, p, -1)
    if wire:
        wire_to_ground(c, True)
    if flow:
        c.arrow((1.6, -0.35), (1.6, -1.25), color=NEG, width=style.VECTOR)
        c.label((1.6, -0.8), "e^-", pos="right", color=NEG, size="footnotesize")


ALT = ("Four panels of a metal sphere on an insulating stand and a negative rod. Panel a: the rod is near; the free "
       "electrons of the sphere gather on the far side, leaving the near side positive. Panel b: a wire connects the "
       "far side to the ground; electrons flow from the sphere to the ground. Panel c: the ground wire is removed "
       "while the rod stays; the sphere has a positive net charge on its near side. Panel d: the rod is removed; the "
       "positive charge spreads over the whole sphere.")


@figure("e1-01-induction", size=(FULL, 3.6), panels=4, cols=2, alt=ALT)
def induction(a, b, c, d):
    stage(a)
    a.caption = "rod near"
    stage(b, minus=(), wire=True, flow=True)
    b.caption = "grounded"
    stage(c, minus=())
    wire_to_ground(c, False)
    c.caption = "ground removed"
    stage(d, rod_on=False, plus=ALL, minus=())
    d.caption = "rod taken away"
