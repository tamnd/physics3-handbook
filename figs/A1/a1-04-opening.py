"""A1, Chapter 4, fig:tel-opening. The primary mirror of the Extremely Large Telescope of ESO beside a person 1.75 m
tall, to scale.

The mirror is a model of the layout, not the plan of ESO: hexagonal segments 1.45 m across from corner to corner
(ESO, refs/eso2026m1.yaml), with gaps of 4 mm, on a hexagonal grid about the centre. The segments whose centres lie
between 2.0 m and 18.75 m from the centre make the mirror: the seven at the centre are left out for the hole, and
the outer edge comes to 39 m across. The program checks that this gives the 798 segments of ESO, six sectors of 133,
and the diameter of 39 m. (a) The whole mirror and the person at one scale. (b) Seven segments near the rim and the same
person, four times larger.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

SEG = 1.45                         # m, from corner to corner
GAP = 0.004                        # m
PITCH = math.sqrt(3) / 2 * SEG + GAP   # m, from centre to centre
R_IN, R_OUT = 2.0, 18.75           # m, the band of the centres
PERSON = 1.75                      # m
ZOOM = 4.0                         # the scale of panel (b) against panel (a)


def centres():
    out = []
    for q in range(-20, 21):
        for r in range(-20, 21):
            x, y = PITCH * (q + r / 2), PITCH * math.sqrt(3) / 2 * r
            if R_IN < math.hypot(x, y) <= R_OUT:
                out.append((x, y))
    return out


def hexagon(p, s=SEG / 2, k=1.0):
    """The corners of a segment with the centre p and the corner radius s, pointed up and down."""
    return [(p[0] + k * s * math.cos(math.radians(90 + 60 * i)), p[1] + k * s * math.sin(math.radians(90 + 60 * i)))
            for i in range(6)]


CS = centres()
EDGE = max(math.hypot(*p) for p in CS) + SEG / 2
assert len(CS) == 798 and len(CS) % 6 == 0 and len(CS) // 6 == 133
assert abs(2 * EDGE - 39.0) < 0.5                     # the mirror is 39 m across

ALT = ("(a) A model of the primary mirror of the Extremely Large Telescope, seen face on: a disc 39 metres across "
       "made of 798 small hexagons with a small hole at the centre. A stick figure of a person 1.75 metres tall stands "
       "beside the lower right of the mirror, about as tall as one hexagon is wide. A bar shows 10 metres. (b) Seven "
       "hexagons near the rim, each 1.45 metres across, beside the same person, four times larger.")


@figure("a1-04-opening", size=(FULL, 3.5), alt=ALT)
def opening(c):
    fill = tint("muted", 0.8)
    for p in CS:
        c.polygon(hexagon(p), fill=fill, color="mutedtext", width=0.15)
    # the person beside the rim, feet at the level of the lowest segments
    y0 = -EDGE
    ph.person(c, (EDGE + 1.6, y0), h=PERSON)
    # the diameter
    c.arrow((-EDGE, EDGE + 1.6), (EDGE, EDGE + 1.6), both=True, width=0.5)
    c.label((0, EDGE + 1.6), r"39\ \mathrm{m}", pos="above", gap=2)
    # a scale bar of 10 m
    c.segment((-EDGE, y0 - 1.6), (-EDGE + 10, y0 - 1.6), width=1.0)
    for x in (-EDGE, -EDGE + 10):
        c.segment((x, y0 - 2.1), (x, y0 - 1.1), width=0.5)
    c.label((-EDGE + 5, y0 - 1.6), r"10\ \mathrm{m}", pos="below", gap=2)
    c.text((-EDGE - 1.0, EDGE + 1.6), "(a)", pos="left")
    # the seven segments of the rim, marked on (a)
    # a segment two rows in from the rim, on the right, and its six neighbours
    hub = min(CS, key=lambda p: math.hypot(p[0] - (R_OUT - 2 * PITCH), p[1]))
    near = sorted(CS, key=lambda p: math.hypot(p[0] - hub[0], p[1] - hub[1]))[:7]
    assert all(math.hypot(p[0] - hub[0], p[1] - hub[1]) < 1.01 * PITCH for p in near)
    # (b): the seven segments, four times larger, with the person
    ox, oy = EDGE + 15.0, -1.0
    mid = np.mean(np.array(near), axis=0)
    for p in near:
        c.polygon(hexagon(p), color="accent", width=0.6)
    for p in near:
        q = (ox + ZOOM * (p[0] - mid[0]), oy + ZOOM * (p[1] - mid[1]))
        c.polygon(hexagon(q, k=ZOOM), fill=fill, color="mutedtext", width=0.4)
    low = min(oy + ZOOM * (p[1] - mid[1]) for p in near) - ZOOM * SEG / 2
    xr = max(ox + ZOOM * (p[0] - mid[0]) for p in near) + ZOOM * SEG / 2
    ph.person(c, (xr + 2.0, low), h=ZOOM * PERSON)
    p0 = min(near, key=lambda p: (p[1], p[0]))
    q0 = (ox + ZOOM * (p0[0] - mid[0]), oy + ZOOM * (p0[1] - mid[1]))
    c.arrow((q0[0] - ZOOM * SEG / 2, low - 1.2), (q0[0] + ZOOM * SEG / 2, low - 1.2), both=True, width=0.5)
    c.label((q0[0], low - 1.2), r"1.45\ \mathrm{m}", pos="below", gap=2)
    c.label((xr + 2.0 + 1.6, low + ZOOM * PERSON / 2), r"1.75\ \mathrm{m}", pos="right", gap=2)
    top = max(oy + ZOOM * (p[1] - mid[1]) for p in near) + ZOOM * SEG / 2
    c.text((ox - 7.0, top + 2.0), "(b)", pos="right")
