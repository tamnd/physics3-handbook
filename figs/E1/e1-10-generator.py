"""E1, Chapter 10, fig:far-generator. An AC generator, not to scale.

A rectangular coil turns about a vertical axis between the poles of a magnet, whose field B points from N (left) to
S (right). The drawing is a view from the front and a little above: a point at the depth z (toward the reader) is
drawn TILT z lower. The coil makes the angle theta = omega t: its unit normal n = (cos theta, 0, sin theta) makes the
angle theta with B = (1, 0, 0), and its plane holds the axis and the direction (-sin theta, 0, cos theta). Here theta
is 50 degrees; seen at a slant the angle looks smaller on the page. Below the coil the shaft carries two slip rings;
two brushes touch them and join the coil to a lamp outside.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph
from _e1_10 import ring_points

TILT = 0.42
THETA = math.radians(50)
CY, A, HB = 1.3, 0.85, 0.6          # the centre of the coil, its half width and half height
N_HAT = np.array([math.cos(THETA), 0.0, math.sin(THETA)])
E_HAT = np.array([-math.sin(THETA), 0.0, math.cos(THETA)])
assert abs(N_HAT @ E_HAT) < 1e-12 and abs(N_HAT @ [0, 1, 0]) < 1e-12          # n is normal to the coil
assert abs(math.degrees(math.acos(N_HAT @ [1, 0, 0])) - 50) < 1e-9            # the angle of n with B
RINGS = (0.15, -0.35)              # the heights of the slip rings
RS, BAND = 0.26, 0.09              # their radius and width

ALT = ("A sketch of an AC generator. A north pole block on the left and a south pole block on the right have a "
       "field B pointing from left to right between them. A rectangular coil in the gap turns about a vertical "
       "axis, with a curved arrow omega at the top. Its normal n makes the angle theta with B. Below the coil, two "
       "slip rings on the shaft touch two brushes, which join a lamp outside.")


def page(p):
    """The point (x, y, z) of space on the page."""
    x, y, z = p
    return np.array([x, y - TILT * z])


def slip_ring(c, y):
    """A short band round the shaft at the height y: two ellipses and the sides, filled white."""
    t, top, _ = ring_points((0, y), RS, "y", TILT)
    _, bot, depth = ring_points((0, y - BAND), RS, "y", TILT)
    near = depth >= 0
    c.path(np.concatenate([top[t >= math.pi], bot[near]]), color=None, closed=True, fill="white")
    c.path(top, color="ink", width=style.VECTOR, closed=True)
    c.path(bot[near], color="ink", width=style.VECTOR)
    for s in (1, -1):
        c.path([(s * RS, y), (s * RS, y - BAND)], color="ink", width=style.VECTOR)


@figure("e1-10-generator", size=(WIDE, 3.2), alt=ALT)
def generator(c):
    # the poles
    c.path([(-2.1, 0.3), (-1.25, 0.3), (-1.25, 2.3), (-2.1, 2.3)], color="ink", width=style.VECTOR, closed=True,
           fill=tint("accent", style.REGION))
    c.path([(1.25, 0.3), (2.1, 0.3), (2.1, 2.3), (1.25, 2.3)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    c.text((-1.675, 1.3), "N", size="small")
    c.text((1.675, 1.3), "S", size="small")
    # the field between them
    for y in (0.5, 1.3, 2.1):
        c.arrow((-1.2, y), (1.2, y), color="accent", width=style.VECTOR)
    c.label((0.9, 2.1), r"\mathbf{B}", pos="above", color="accent", gap=3)
    # the axis and the shaft
    c.path([(0, 2.85), (0, -0.85)], color="muted", width=style.CONSTR, dash="dash dot")
    c.path([(0, CY - HB), (0, -0.75)], color="ink", width=1.6)
    # the leads from the coil to the rings, behind the rings
    c.path([(-0.08, CY - HB), (-0.08, RINGS[0])], color="ink", width=style.VECTOR)
    c.path([(0.08, CY - HB), (0.08, RINGS[1])], color="ink", width=style.VECTOR)
    for y in RINGS:
        slip_ring(c, y)
    # the coil: two turns drawn a little apart
    for d in (0.0, 0.05):
        corners = [page((s * (A - d) * E_HAT[0], CY + t * (HB - d), s * (A - d) * E_HAT[2]))
                   for s, t in ((1, -1), (1, 1), (-1, 1), (-1, -1))]
        c.path(corners, color="ink", width=style.CURVE, closed=True)
    # the normal and the angle
    o = page((0, CY, 0))
    tip = page(np.array([0, CY, 0]) + 0.95 * N_HAT)
    c.arrow(o, tip, color="ink", width=style.VECTOR, label=r"\hat{\mathbf{n}}", pos="below right")
    c.angle(o, tip, o + (1, 0), label=r"\theta", r=20)
    # the turning
    t, pts, _ = ring_points((0, 2.55), 0.32, "y", TILT)
    arc = (t > 0.5 * math.pi - 1.3) & (t < 0.5 * math.pi + 1.3)
    c.path(pts[arc], color="ink", width=style.VECTOR, arrow="->")       # clockwise seen from above: theta grows
    c.label(pts[int(np.argmin(np.abs(t - 0.5 * math.pi - 1.3)))], r"\omega", pos="left", gap=3)
    # the brushes and the lamp outside
    ys = [y - 0.5 * BAND for y in RINGS]
    for y in ys:
        c.path([(RS, y - 0.06), (RS + 0.22, y - 0.06), (RS + 0.22, y + 0.06), (RS, y + 0.06)], color="ink",
               width=style.VECTOR, closed=True, fill=tint("muted", 0.6))
    ph.wire(c, [(RS + 0.22, ys[0]), (1.5, ys[0])])
    ph.wire(c, [(RS + 0.22, ys[1]), (1.5, ys[1])])
    ph.lamp(c, (1.5, ys[0]), (1.5, ys[1]), r=0.16)
    c.text((-RS, 0.5 * (ys[0] + ys[1])), "slip rings", pos="left", gap=5)
    c.text((RS + 0.11, ys[1] - 0.06), "brushes", pos="below", gap=4)
