"""T1, Chapter 3, fig:hwk-molecules. What the internal energy holds.

(a) Atoms of helium in a box: each flies from place to place, an arrow for its velocity. (b) Molecules of nitrogen,
two atoms each: they fly and they turn (a curved arrow on each). (c) The atoms of a solid in a square array, joined
to their neighbours by bonds drawn as springs; each shakes about its place (a short double arrow on some). The places
and the arrows are set by hand. Asserted: every arrow stays inside its box, and the atoms of helium are apart.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 1.6
# (position, angle of the velocity in degrees, length of the arrow)
HE_SPEC = [((0.3, 0.3), 30, 0.22), ((0.85, 0.25), 150, 0.18), ((1.35, 0.35), 80, 0.24),
           ((0.3, 0.85), 260, 0.2), ((0.8, 0.8), 10, 0.25), ((1.3, 0.9), 200, 0.17),
           ((0.35, 1.35), 320, 0.21), ((0.85, 1.3), 110, 0.16), ((1.3, 1.35), 230, 0.23)]
N2_SPEC = [((0.4, 0.4), 40, 0.22), ((1.2, 0.4), 120, 0.2), ((0.8, 0.85), 350, 0.24),
           ((0.4, 1.25), 250, 0.2), ((1.2, 1.25), 200, 0.22)]


def spread(spec):
    out = []
    for p, deg, s in spec:
        a = math.radians(deg)
        out.append((p, (p[0] + s * math.cos(a), p[1] + s * math.sin(a)), a))
    return out


HE = spread(HE_SPEC)
N2 = spread(N2_SPEC)
assert all(0.05 < v < L - 0.05 for _, q, _ in HE + N2 for v in q)
assert all(math.dist(p, r) > 0.4 for i, (p, _, _) in enumerate(HE) for r, _, _ in HE[i + 1:])
GRID = [(0.3 + 0.5 * i, 0.3 + 0.5 * j) for j in range(3) for i in range(3)]

ALT = ("Three square boxes. (a) Helium: nine atoms, each with an arrow for its velocity, in all directions. (b) "
       "Nitrogen: five molecules of two atoms each, with an arrow for the velocity of each and a curved arrow showing "
       "that it turns. (c) A solid: nine atoms in a square array, joined to their neighbours by springs, some with "
       "short double arrows showing that they shake about their places.")


def box(c):
    c.path([(0, 0), (L, 0), (L, L), (0, L)], color="ink", width=style.CURVE, closed=True)


@figure("t1-03-molecules", size=(FULL, 2.2), panels=3, alt=ALT)
def molecules(a, b, s):
    box(a)
    for p, q, _ in HE:
        a.arrow(p, q, color="accent", width=style.VECTOR)
        a.point(p, r=2.2)
    a.caption = "helium"

    box(b)
    for p, q, ang in N2:
        t = ang + math.pi / 2           # the axis of the molecule, across its velocity
        d = (0.07 * math.cos(t), 0.07 * math.sin(t))
        b.arrow(p, q, color="accent", width=style.VECTOR)
        b.path([(p[0] - d[0], p[1] - d[1]), (p[0] + d[0], p[1] + d[1])], color="ink", width=style.VECTOR)
        b.point((p[0] - d[0], p[1] - d[1]), r=2.2)
        b.point((p[0] + d[0], p[1] + d[1]), r=2.2)
        b.arc(p, 0.15, math.degrees(ang) + 40, math.degrees(ang) + 160, color="ink", width=style.CTRL, arrow="->")
    b.caption = "nitrogen"

    box(s)
    for i, p in enumerate(GRID):
        if i % 3 < 2:
            ph.spring(s, p, GRID[i + 1], coils=4, width=0.08, lead=0.06)
        if i < 6:
            ph.spring(s, p, GRID[i + 3], coils=4, width=0.08, lead=0.06)
    for i, p in enumerate(GRID):
        s.point(p, r=2.6)
        if i in (0, 4, 8):
            s.arrow((p[0] - 0.14, p[1] + 0.14), (p[0] + 0.14, p[1] - 0.14), color="accent", width=style.VECTOR,
                    both=True)
    s.caption = "a solid"
