"""E1, Chapter 7, fig:mag-opening. Oersted's needle, and the aurora.

(a) Oersted's experiment of 1820 from above, north at the top. The wire runs north and south above the needle, with
the current I toward the north. Below a wire with a northward current the field of the wire points west, so the north
end of the needle turns toward the west, the left. The dashed outline is the needle with no current. The angle is
drawn for a wire field about 1.4 times the horizontal field of the Earth, atan(1.4) = 54 degrees. (b) Field lines of a
dipole, r = L cos^2(latitude), in the accent; a particle path drawn as a spiral round the line L = 6 comes down near
the pole, where an aurora ring is marked. Not to scale.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_07 import dipole_line

TURN = math.degrees(math.atan(1.4))      # the turn of the needle, 54 degrees toward the west
assert 50 < TURN < 60

ALT = ("Two panels. The first is a view from above of a compass needle under a wire that runs from south to north. "
       "A current I flows north in the wire. The needle has turned away from the wire, with its north end toward the "
       "west; a dashed outline shows where it lay with no current. The second panel shows the Earth with the field "
       "lines of a magnet, in loops from the south to the north. A spiral path comes from the right along one field "
       "line and reaches the Earth near the north pole, where a ring marks the aurora. The second panel is not to "
       "scale.")


def needle(c, ang, dash="solid", fill=True):
    """A compass needle at the origin, its north end at the angle ang (degrees from +x)."""
    a = math.radians(ang)
    u = np.array([math.cos(a), math.sin(a)])
    n = np.array([-u[1], u[0]])
    L, w = 0.85, 0.12
    north = [L * u, w * n, -w * n]
    south = [-L * u, w * n, -w * n]
    if fill:
        c.polygon(north, fill="black", color="ink", width=style.CTRL, dash=dash)
        c.polygon(south, fill="white", color="ink", width=style.CTRL, dash=dash)
    else:
        c.polygon([L * u, w * n, -L * u, -w * n], color="muted", width=style.CTRL, dash=dash)
    return u


def spiral_along(pts, amp=0.06, turns=30):
    """A wiggle along the polyline pts: a helix round it seen from the side."""
    pts = np.asarray(pts, float)
    d = np.gradient(pts, axis=0)
    d = d / np.linalg.norm(d, axis=1)[:, None]
    n = np.stack([-d[:, 1], d[:, 0]], axis=1)
    s = np.linspace(0, 2 * math.pi * turns, len(pts))
    return pts + amp * np.sin(s)[:, None] * n


@figure("e1-07-opening", size=(FULL, 2.7), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def opening(a, b):
    # (a) the compass under the wire
    a.circle((0, 0), 1.05, color="ink", width=style.VECTOR)
    for k in range(0, 360, 30):
        t = math.radians(k)
        a.segment((0.95 * math.cos(t), 0.95 * math.sin(t)), (1.05 * math.cos(t), 1.05 * math.sin(t)),
                  color="muted", width=style.CTRL)
    for word, (x, y) in (("N", (-0.3, 1.24)), ("S", (-0.3, -1.24)), ("W", (-1.3, 0)), ("E", (1.3, 0))):
        a.text((x, y), word, pos="center", size="small")
    needle(a, 90, dash="dashed", fill=False)
    needle(a, 90 + TURN)
    a.angle((0, 0), (0, 1), (math.cos(math.radians(90 + TURN)), math.sin(math.radians(90 + TURN))), r=22)
    # the wire above the needle, south to north
    a.path([(0.0, -1.7), (0.0, 1.7)], color="ink", width=2.2)
    a.arrow((0.18, 0.9), (0.18, 1.5), color="accent", width=style.VECTOR, label="I", pos="right")
    a.text((0.08, -1.55), "wire above the needle", pos="right", size="small")
    a.caption = "Oersted, 1820"

    # (b) the Earth, field lines and an aurora
    b.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill="white")
    for L in (1.6, 2.4, 3.6, 6.0):
        p = dipole_line(L)
        b.curve(p, color="accent", width=style.VECTOR)
        b.curve(p * np.array([-1, 1]), color="accent", width=style.VECTOR)
    # a spiral path along the line L = 6 on the right, coming down to the north
    p = dipole_line(6.0)
    p = p[p[:, 1] > 0.05]
    w = spiral_along(p, amp=0.1, turns=16)
    b.curve(w, color="ink", width=style.CTRL)
    # the words sit above the loop L = 6 on the right; the arrow points down to the spiral on it
    b.arrow((5.5, 2.55), (5.05, 2.05), color="ink", width=style.VECTOR)
    b.text((6.1, 2.6), "from the Sun", pos="above left", size="small")
    # the aurora: short thick arcs where the lines L = 6 meet the ground
    lam = math.degrees(math.acos(math.sqrt(1 / 6.0)))
    for sx in (1, -1):
        for sz in (1, -1):
            t0 = math.radians(lam - 3)
            t1 = math.radians(lam + 7)
            ts = np.linspace(t0, t1, 12)
            b.path(np.stack([sx * 1.06 * np.cos(ts), sz * 1.06 * np.sin(ts)], axis=1), color="accent", width=3.6)
    # the words above the north pole, where no line passes, with leaders to the two northern arcs
    b.text((0.0, 1.85), "aurora", pos="above", size="small")
    for sx in (1, -1):
        b.segment((sx * 0.15, 1.85), (sx * 0.4, 1.15), color="muted", width=style.CONSTR)
    # the name under the south pole, with a leader up to the Earth: the word does not fit in the circle in vi
    b.segment((0.0, -1.0), (0.0, -1.9), color="muted", width=style.CONSTR)
    b.text((0.0, -1.9), "Earth", pos="below", size="small")
    b.text((-6.1, 2.6), "not to scale", pos="above right", size="small", color="mutedtext")
    b.caption = "the aurora"
