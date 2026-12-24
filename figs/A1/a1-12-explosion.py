"""A1, Chapter 12, fig:bbg-explosion. The wrong picture and the right one. Left: an explosion, a cloud of pieces
flying out from a centre into empty space, with an edge. Right: the expansion of the universe, the same window on
space earlier and later; the galaxies fill all of space, every distance doubles, and the grid runs past the window
on every side, so there is no centre and no edge.

A diagram, with no data. In the explosion the speed of each piece grows with its distance from the centre (each has
kept its speed since the start, v = r / t), so a Hubble law alone does not tell the two apart; the centre, the edge
and the empty space around do. The expansion is that of fig:bbg-grid. The program checks that every distance of the
grid doubles and that the window cuts the grid on all four sides.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

R_EDGE = 1.05
RINGS = [(0.45, 8), (0.8, 14)]                   # (radius, number of pieces)
STEP = 0.1                                       # the length of an arrow over the radius of its piece
HALF = 0.82                                      # half the side of a window
S1 = 0.25                                        # the spacing of the grid earlier; later 2 S1
CX1, CX2 = 2.5, 4.55                             # the centres of the two windows


def lattice(s: float) -> np.ndarray:
    """The points of a grid of spacing s, offset from the centre of the window by s/2, inside the window."""
    k = np.arange(-10, 11) * s + s / 2
    p = np.array([(x, y) for y in k for x in k])
    return p[(abs(p[:, 0]) < HALF - 0.03) & (abs(p[:, 1]) < HALF - 0.03)]


EARLY, LATE = lattice(S1), lattice(2 * S1)
PAIR = np.array([[S1 / 2, S1 / 2], [S1 / 2 + S1, S1 / 2]])     # two neighbours earlier

assert len(EARLY) == 36 and len(LATE) == 16
assert np.allclose(np.sort(2 * EARLY[np.all(abs(2 * EARLY) < HALF - 0.03, axis=1)], axis=0), np.sort(LATE, axis=0))
assert EARLY[:, 0].max() + S1 > HALF and EARLY[:, 0].min() - S1 < -HALF                # the grid goes on outside
assert LATE[:, 1].max() + 2 * S1 > HALF and LATE[:, 1].min() - 2 * S1 < -HALF
assert np.isclose(np.linalg.norm(2 * PAIR[1] - 2 * PAIR[0]), 2 * S1)
assert all(r * (1 + 2.2 * STEP) + 0.05 < R_EDGE for r, _ in RINGS)                     # the arrows stay inside

ALT = ("Two pictures side by side. Left, an explosion: a dot at the centre and pieces on two rings around it, "
       "each with an arrow pointing away from the centre, longer for the pieces farther out. A dashed circle marks "
       "the edge of the cloud, with empty space outside. Right, the expansion of the universe: two square windows "
       "on the same part of space, earlier and later. Earlier, dots fill the window in a close grid; later, the "
       "dots are twice as far apart. In both the grid runs past the window on every side. Two neighbouring "
       "galaxies, marked in colour, are a distance d apart earlier and 2d apart later. There is no centre and no "
       "edge.")


@figure("a1-12-explosion", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def explosion(c):
    c.circle((0, 0), R_EDGE, color="muted", width=style.CTRL, dash="dashed")
    for r, n in RINGS:
        for j in range(n):
            t = 2 * math.pi * (j + 0.5 * (n % 2)) / n
            u = np.array([math.cos(t), math.sin(t)])
            c.point(r * u, color="ink", r=1.4)
            c.arrow(r * u + 0.05 * u, r * u * (1 + STEP * 2.2) + 0.05 * u, color="muted", width=style.CONSTR)
    c.point((0, 0), color="accent", r=2.4)
    c.text((0, 0), "centre", pos="below", gap=4, color="accent")
    c.text((0.71 * R_EDGE, -0.71 * R_EDGE), "edge", pos="below right", gap=3, color="muted")
    c.text((0, R_EDGE + 0.14), "empty space", pos="above", gap=2, color="muted")
    c.text((0, -R_EDGE - 0.3), "explosion", pos="below", gap=2)
    for cx, pts, word, pair in ((CX1, EARLY, "earlier", PAIR), (CX2, LATE, "later", 2 * PAIR)):
        o = np.array([cx, 0.0])
        c.path([o + (-HALF, -HALF), o + (HALF, -HALF), o + (HALF, HALF), o + (-HALF, HALF)], color="muted",
               width=style.CONSTR, closed=True)
        for p in pts:
            c.point(o + p, color="ink", r=1.4)
        for p in pair:
            c.point(o + p, color="accent", r=2.0)
        for p in pair:                                 # a dimension line from centre to centre
            c.path([o + p + (0, 0.06), o + p + (0, 0.12)], color="accent", width=style.CONSTR)
        c.path([o + pair[0] + (0, 0.09), o + pair[1] + (0, 0.09)], color="accent", width=style.CTRL)
        c.label(o + (pair[0] + pair[1]) / 2 + (0, 0.09), "d" if word == "earlier" else "2d", pos="above", gap=1,
                color="accent")
        c.text(o + (0, HALF), word, pos="above", gap=3)
    c.arrow((CX1 + HALF + 0.1, 0), (CX2 - HALF - 0.1, 0), color="ink", width=style.CTRL)
    c.text(((CX1 + CX2) / 2, -R_EDGE - 0.3), "expansion: no centre, no edge", pos="below", gap=2)
