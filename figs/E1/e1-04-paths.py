"""E1, Chapter 4, fig:pot-paths. The work of the force of a point charge does not depend on the path.

Q is at the origin. A is at the distance r_A = 1.2 and B at r_B = 2.6 (units of the drawing). Panel (a): the straight
path from A to B and a detour that swings round Q. Panel (b): the detour replaced by a staircase of steps along
circles round Q (no work: the force is radial) and radial steps (the work kqQ dr/r^2). The radial steps of the
staircase cover the distances from r_A to r_B, so their works add to kqQ (1/r_A - 1/r_B), as on the straight path.
The staircase follows the detour through 9 sample points, so its radial steps go out and back where the detour does.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = (0.0, 0.0)
TA, TB = math.radians(-20), math.radians(40)
RA, RB = 1.2, 2.6
A = (RA * math.cos(TA), RA * math.sin(TA))
B = (RB * math.cos(TB), RB * math.sin(TB))


def detour(t):
    """A path from A (t = 0) to B (t = 1) that swings round Q through angles up to 200 degrees."""
    th = TA - math.radians(200) * math.sin(math.pi * t) ** 1.0 * (1 - t) + (TB - TA) * t
    r = RA + (RB - RA) * t + 0.9 * math.sin(math.pi * t)
    return np.array([r * math.cos(th), r * math.sin(th)])


TS = np.linspace(0, 1, 301)
PATH = np.array([detour(t) for t in TS])
assert np.allclose(PATH[0], A) and np.allclose(PATH[-1], B)


def polar(p):
    return math.hypot(*p), math.atan2(p[1], p[0])


def staircase(n=9):
    """Arc then radial steps through n + 1 points of the detour. Returns the arcs and the radial steps."""
    pts = [detour(t) for t in np.linspace(0, 1, n + 1)]
    arcs, rads = [], []
    for p, q in zip(pts[:-1], pts[1:], strict=True):
        r0, t0 = polar(p)
        r1, t1 = polar(q)
        while t1 - t0 > math.pi:
            t1 -= 2 * math.pi
        while t0 - t1 > math.pi:
            t1 += 2 * math.pi
        ts = np.linspace(t0, t1, 30)
        arcs.append(np.stack([r0 * np.cos(ts), r0 * np.sin(ts)], axis=1))
        rads.append((np.array([r0 * math.cos(t1), r0 * math.sin(t1)]), np.array([r1 * math.cos(t1), r1 * math.sin(t1)])))
    return arcs, rads


ARCS, RADS = staircase()
# the radial steps add up to the change of r from r_A to r_B
assert abs(sum(math.hypot(*b) - math.hypot(*a) for a, b in RADS) - (RB - RA)) < 1e-9

ALT = ("Two panels with a fixed charge Q and two points A and B at different distances from it, with dashed circles "
       "through A and B centred on Q. In the first panel a straight path and a long curved detour join A to B. In the "
       "second panel the detour is replaced by a staircase of short arcs round Q, drawn dashed, and short radial "
       "steps, drawn solid.")


def common(c):
    for r in (RA, RB):
        c.circle(Q, r, color="muted", width=style.CONSTR, dash="dashed")
    ph.charge(c, Q, 1.0, r=0.17)
    c.label(Q, "Q", pos="below left", gap=8)
    c.point(A, "A", pos="right")
    c.point(B, "B", pos="above right")


@figure("e1-04-paths", size=(FULL, 2.7), panels=2, alt=ALT)
def paths(a, b):
    common(a)
    a.arrow(A, B, color="ink", width=style.VECTOR)
    a.path(PATH, color="accent", width=style.CURVE)
    k = 150
    a.arrow(PATH[k - 1], PATH[k + 1], color="accent", width=style.CURVE)
    a.label((RA * 0.55, -0.12), "r_A", pos="below", color="mutedtext")
    a.label((2.35 * math.cos(math.radians(75)), 2.35 * math.sin(math.radians(75))), "r_B", pos="center",
            color="mutedtext")                                        # inside the circle r_B, clear of it
    a.caption = "two paths"
    common(b)
    for arc in ARCS:
        b.path(arc, color="muted", width=style.VECTOR, dash="dashed")
    for p, q in RADS:
        b.path([p, q], color="accent", width=style.CURVE)
    b.caption = "radial steps and arcs"
