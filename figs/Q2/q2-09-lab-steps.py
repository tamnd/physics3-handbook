"""Q2, Chapter 9, fig:spn-lab-steps. A belt with two twists that loses them while its end does not turn.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

# The belt is a list of turns. Place s has the turn of the unit quaternion on a circle through 1 on the unit sphere spanned by
# 1, i and j. For the angle 90 degrees the circle is the great circle of a belt with two twists around its own line, for 0
# degrees it has shrunk to the point 1, the flat belt. Both ends always have the turn 1. The line of the belt follows the
# first axis of each place, so this is the shape of a belt that does not stretch.
STEPS = 240


def place(s, angle):
    co, si = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    u = 2 * math.pi * s
    w, x, y = co * co + si * si * math.cos(u), si * math.sin(u), co * si * (1 - math.cos(u))
    along = (w * w + x * x - y * y, 2 * x * y, -2 * w * y)
    face = (2 * w * y, -2 * w * x, w * w - x * x - y * y)
    side = (2 * x * y, w * w - x * x + y * y, 2 * w * x)
    return along, side, face


def belt(angle):
    """The line of the belt with its side and its face at each place."""
    p, out = [0.0, 0.0, 0.0], []
    for k in range(STEPS + 1):
        along, side, face = place(k / STEPS, angle)
        out.append((tuple(p), side, face))
        p = [a + b / STEPS for a, b in zip(p, place((k + 0.5) / STEPS, angle)[0])]
    return out


for angle in (90, 50, 0):
    first, last = place(0, angle), place(1, angle)
    assert all(near(a, b, 9) for p, q in zip(first, last) for a, b in zip(p, q)) and near(first[2][2], 1, 9)
EYE = (math.radians(24), math.radians(52))  # to the side and up


def look(p):
    a, b = EYE
    x, y = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return x, y * math.sin(b) + p[2] * math.cos(b), y * math.cos(b) - p[2] * math.sin(b)


ALT = ("Four pictures of a belt that runs from a book on the left to a buckle on the right. Its marked face is red, the other one is grey. "
       "Picture a: the belt is flat and red all along. Picture b: it has two full twists, and red and grey follow each other. Picture c: "
       "the buckle is nearer to the book, and the belt hangs in an open loop beside the straight line. A dashed line shows the way of "
       "the buckle around the belt. Picture d: the belt is flat and red again.")


def draw(c, at, angle, name, wide=0.055, way=False):
    def put(p):
        q = look(p)
        return at[0] + 6.4 * q[0], at[1] + 6.4 * q[1]
    line = belt(angle)
    tiles = []
    for (p, s, f), (q, t, _) in zip(line, line[1:]):
        four = [tuple(a + wide * b for a, b in zip(p, s)), tuple(a + wide * b for a, b in zip(q, t)),
                tuple(a - wide * b for a, b in zip(q, t)), tuple(a - wide * b for a, b in zip(p, s))]
        top = -look(f)[2] > 0
        tiles.append((sum(look(v)[2] for v in four), four, top))
    c.region([put(v) for v in ((-0.3, -0.16, 0.03), (0.02, -0.16, 0.03), (0.02, 0.16, 0.03), (-0.3, 0.16, 0.03))], color="muted", k=0.6,
             edge="ink")
    if way:
        ends = [belt(k)[-1][0] for k in range(90, -1, -3)]
        c.path([put(p) for p in ends], color="ink", width=style.CTRL, dash="dashed")
        c.arrow(put(ends[21]), put(ends[22]), color="ink", width=style.CTRL)
    for _, four, top in sorted(tiles, key=lambda u: -u[0]):
        q = [put(v) for v in four]
        c.region(q, color="accent" if top else "muted", k=0.35 if top else 0.75)
        c.segment(q[0], q[1], color="ink", width=style.AXIS, layer=1)
        c.segment(q[2], q[3], color="ink", width=style.AXIS, layer=1)
    x, y, z = line[-1][0]
    c.path([put((x + a, y + b, z)) for a, b in ((0, -0.085), (0.13, -0.085), (0.13, 0.085), (0, 0.085))], color="ink", width=style.CURVE,
           closed=True)
    c.arrow(put((x + 0.115, y, z)), put((x + 0.015, y, z)), color="ink", width=style.VECTOR)
    c.text((at[0] + 0.2, at[1] - 1.3), name, pos="right", size="footnotesize", gap=3)


@figure("q2-09-lab-steps", size=(FULL, 3.2), alt=ALT)
def lab_steps(c):
    draw(c, (0, 0), 0, "(a)")
    draw(c, (9.4, 0), 90, "(b)")
    draw(c, (0, -5.2), 50, "(c)", way=True)
    draw(c, (9.4, -5.2), 0, "(d)")
