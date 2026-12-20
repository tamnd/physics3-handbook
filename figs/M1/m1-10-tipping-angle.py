"""M1, Chapter 10, fig:tipping-angle. Three bodies at their tipping angles, each with its centre of gravity right above
the edge of its base. (a) The box of fig:stability-energy (b = 0.40 m, h = 0.80 m): arctan(0.20/0.40) = 26.6 degrees.
(b) The bus of ex:bus-tipping (centre of gravity 1.2 m up, track 2.5 m): arctan(1.25/1.2) = 46.2 degrees. (c) The Tower
of Pisa as a rigid body on rigid ground (centre of gravity 22.6 m above the foundation, base 19.6 m wide):
arctan(9.8/22.6) = 23.4 degrees. Each panel has its own scale."""

import math

from _m1_10 import BODY, GROUND, add, cg_mark, ground, rot

from phb.figlib import FULL, figure, style, tint

BOX = math.degrees(math.atan(0.20 / 0.40))
BUS = math.degrees(math.atan(1.25 / 1.2))
PISA = math.degrees(math.atan(9.8 / 22.6))
assert round(BOX, 1) == 26.6 and round(BUS) == 46 and round(PISA) == 23

ALT = ("Three drawings in a row, each tilted to the right about the lower right edge of its base, with its centre of "
       "gravity marked and a dashed vertical line from it down through that edge. (a) A tall box at 26.6 degrees. "
       "(b) A bus seen from the front, tilted about its right wheels, at 46 degrees. (c) The Tower of "
       "Pisa, a tall cylinder on a wider foundation, at 23 degrees. The panels are not to the same scale.")


def tipped(c, edge, deg, shapes, g, col="ink"):
    """Draw the polygons in shapes (in the frame of the body, with the pivot edge at the origin) turned by -deg about
    edge, and the centre of gravity g with its vertical; gives the centre of gravity in the drawing."""
    for pts, fill in shapes:
        c.polygon([add(edge, rot(p, -deg)) for p in pts], fill=fill, color=col, width=style.VECTOR)
    q = add(edge, rot(g, -deg))
    assert abs(q[0] - edge[0]) < 1e-9          # right above the edge
    cg_mark(c, q, r=0.06)
    c.segment((q[0], q[1] + 0.2), (q[0], edge[1] - 0.05), color="accent", width=style.CTRL, dash="dashed")
    return q


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@figure("m1-10-tipping-angle", size=(FULL, 2.4), alt=ALT)
def tipping(c):
    # (a) the box, 1 unit for each metre x 2
    s = 2.0
    e = (0.9, 0.0)
    ground(c, -0.1, 1.8, 0.0, step=0.2, depth=0.12, color=GROUND)
    tipped(c, e, BOX, [(rect(-0.40 * s, 0, 0, 0.80 * s), BODY)], (-0.20 * s, 0.40 * s))
    c.angle(e, add(e, rot((-1, 0), -BOX)), add(e, (-1, 0)), label="26.6^\\circ", r=26)
    c.text((0.9, -0.5), "(a)", pos="center")
    # (b) the bus, 0.5 unit for each metre, seen from the front: the tyres are dark rectangles under the body, 2.5 m
    # apart from the outer face of one to the outer face of the other; it turns about the outer lower edge of a tyre
    s = 0.5
    e = (3.3, 0.0)
    ground(c, 2.2, 4.1, 0.0, step=0.2, depth=0.12, color=GROUND)
    tyres = [(rect(-0.3 * s, 0, 0, 0.9 * s), "ink"), (rect(-2.5 * s, 0, -2.2 * s, 0.9 * s), "ink")]
    body = rect(-2.55 * s, 0.6 * s, 0.05 * s, 3.0 * s)
    win = (rect(-2.3 * s, 2.0 * s, -0.2 * s, 2.7 * s), tint("ink", 0.7))
    tipped(c, e, BUS, tyres + [(body, tint("ink", 0.9)), win], (-1.25 * s, 1.2 * s))
    c.angle(e, add(e, rot((-1, 0), -BUS)), add(e, (-1, 0)), label="46^\\circ", r=22)
    c.text((3.2, -0.5), "(b)", pos="center")
    # (c) the tower, 0.045 unit for each metre
    s = 0.045
    e = (6.6, 0.0)
    ground(c, 5.0, 7.6, 0.0, step=0.2, depth=0.12, color=GROUND)
    found = rect(-19.6 * s, 0, 0, 3.0 * s)
    shaft = rect(-17.55 * s, 3.0 * s, -2.05 * s, 52.0 * s)
    bell = rect(-13.3 * s, 52.0 * s, -6.3 * s, 58.0 * s)
    tipped(c, e, PISA, [(found, tint("ink", 0.7)), (shaft, BODY), (bell, BODY)], (-9.8 * s, 22.6 * s))
    c.angle(e, add(e, rot((-1, 0), -PISA)), add(e, (-1, 0)), label="23^\\circ", r=22)
    c.text((6.3, -0.5), "(c)", pos="center")
