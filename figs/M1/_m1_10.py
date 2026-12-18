"""M1, Chapter 10: the shared numbers and drawings of the figures of Statics.

The forces have one colour each, as in Chapter 4: weight in the first series colour, a contact or support force (a
normal force, a pivot, a hinge, a joint) in the third, friction in the second, tension (a cable, a rope, a muscle) in
the fourth, and a push of a hand in ink. A figure with these colours does not use the accent; a graph or a drawing
with no forces uses the accent and no series colour.

Each number that a figure draws is computed here or in its program from the data of the text, and checked with an
assert against the value that the text prints.
"""

import math

from _m1_04 import (BODY, BODY2, FRICTION, GROUND, NORMAL, PUSH, TENSION, WEIGHT, Frame, add, ceiling, force, ground,
                    mul, polar, rot, wall)

from phb.figlib import style, tint

G = 9.81  # m/s^2, the value of g in the text of the chapter
SUPPORT = NORMAL  # the colour of each support force: a pivot, a hinge, a scale, a joint

__all__ = ["BODY", "BODY2", "FRICTION", "GROUND", "NORMAL", "PUSH", "SUPPORT", "TENSION", "WEIGHT", "Frame", "G",
           "add", "beam", "ceiling", "cg_mark", "force", "ground", "hinge", "ladder_slip_deg", "mul", "person",
           "pin", "polar", "rot", "scaled", "wall", "dim"]


def ladder_slip_deg(mu_f, mu_w):
    """The least angle (degrees) to the floor at which a uniform ladder does not slip, with the coefficient mu_f at the
    floor and mu_w at the wall: tan(theta) = (1 - mu_w mu_f) / (2 mu_f)."""
    return math.degrees(math.atan((1 - mu_w * mu_f) / (2 * mu_f)))


assert abs(ladder_slip_deg(0.35, 0.30) - 51.97) < 0.01


def scaled(k):
    """A function that turns a force in newtons into a length of the drawing, k units for each newton."""
    return lambda f: k * f


def cg_mark(c, p, r=0.09):
    """The mark of a centre of gravity: a circle with two black quarters."""
    c.circle(p, r, color="ink", width=style.CTRL, fill="white")
    for a0 in (0, 180):
        pts = [p] + [add(p, polar(r, a0 + 90 * i / 12)) for i in range(13)]
        c.polygon(pts, fill="ink", color="ink", width=0.1)


def beam(c, x0, x1, y, h=0.12, fill=None, deg=0.0, origin=None):
    """A beam from x0 to x1 with its top face at height y (or, with deg, turned about origin); gives the corners."""
    pts = [(x0, y - h), (x1, y - h), (x1, y), (x0, y)]
    if deg:
        o = origin or (x0, y)
        pts = [add(o, rot((p[0] - o[0], p[1] - o[1]), deg)) for p in pts]
    c.polygon(pts, fill=fill or BODY, color="ink", width=style.VECTOR)
    return pts


def pin(c, p, size=0.22, hatch=True):
    """A pin support: a triangle with its tip at p, standing on a hatched base."""
    a, b = (p[0] - size * 0.7, p[1] - size), (p[0] + size * 0.7, p[1] - size)
    c.polygon([p, a, b], fill=tint("ink", 0.8), color="ink", width=style.VECTOR)
    if hatch:
        ground(c, a[0] - 0.08, b[0] + 0.08, a[1], step=0.12, depth=0.09)


def hinge(c, p, r=0.06):
    """A hinge or a pin joint: a small open circle."""
    c.circle(p, r, color="ink", width=style.VECTOR, fill="white")


def dim(c, p, q, label, off=(0, -0.25), pos="below", math=True):
    """A dimension line from p to q, moved by off, with arrows at both ends and a label at its middle."""
    a, b = add(p, off), add(q, off)
    c.arrow(a, b, color="mutedtext", width=style.CTRL, both=True)
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if math:
        c.label(m, label, pos=pos, color="mutedtext")
    else:
        c.text(m, label, pos=pos, color="mutedtext")


def person(c, foot, h=1.0, lean=0.0, color="ink", arms="down"):
    """A standing stick figure of height h with its feet at foot; gives the point of its centre of gravity."""
    x, y = foot
    hip = (x + lean * 0.5 * h, y + 0.5 * h)
    neck = (x + lean * 0.85 * h, y + 0.83 * h)
    w = style.CURVE
    c.path([(x - 0.08 * h, y), hip, (x + 0.08 * h, y)], color=color, width=w)
    c.path([hip, neck], color=color, width=w)
    if arms == "down":
        c.path([(neck[0] - 0.12 * h, neck[1] - 0.3 * h), neck, (neck[0] + 0.12 * h, neck[1] - 0.3 * h)], color=color,
               width=w)
    elif arms == "forward":
        c.path([neck, (neck[0] + 0.25 * h, neck[1] - 0.1 * h)], color=color, width=w)
    c.circle((neck[0], neck[1] + 0.09 * h), 0.08 * h, color=color, width=style.VECTOR, fill="white")
    return (x + lean * 0.55 * h, y + 0.56 * h)
