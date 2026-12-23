"""A1, Chapter 12, fig:bbg-grid. Why a uniform expansion gives Hubble's law from every galaxy: a grid of galaxies at
time 1, and the same grid at time 2, when the scale factor has doubled, drawn as seen from galaxy A and as seen
from galaxy B.

Every distance doubles, so seen from any galaxy O a galaxy at separation d moves out by d in the same time: its
speed is proportional to its distance, v = H d, with H = (change of a) / (a times the time). Panels (b) and (c)
show the same pattern of galaxies, only shifted: no galaxy is the centre. This is the argument of Hubble's law for
a homogeneous expansion (carroll2007, section 27.2). The program checks that each arrow equals the old separation
and that the two views differ only by a shift.
"""

import numpy as np

from phb.figlib import FULL, figure, style

GRID = np.array([(i, j) for j in range(5) for i in range(5)], dtype=float)
A, B = np.array([2.0, 2.0]), np.array([0.0, 0.0])
GROWTH = 2.0                                   # a(time 2) / a(time 1)
OFF = {"a": np.array([0.0, 0.0]), "b": np.array([7.5, 0.0]), "c": np.array([15.0, -2.0])}


def seen_from(o: np.ndarray) -> np.ndarray:
    """The positions at time 2, with the galaxy o kept in place."""
    return o + GROWTH * (GRID - o)


FROM_A, FROM_B = seen_from(A), seen_from(B)
assert np.allclose(FROM_A - GRID, GRID - A) and np.allclose(FROM_B - GRID, GRID - B)
assert np.allclose(FROM_B - FROM_A, FROM_B[0] - FROM_A[0])          # the two views differ by a shift
assert np.allclose(np.linalg.norm(FROM_A[13] - FROM_A[12]), GROWTH)  # d becomes 2d

ALT = ("Three panels. (a) Time 1: a square grid of 25 galaxies, one unit apart, with galaxy A at the centre and "
       "galaxy B at the lower left corner; the distance from A to its right-hand neighbour is marked d. (b) Time 2, "
       "seen from A: every distance has doubled, A stays in place, and an arrow from the old place of each galaxy "
       "to its new one shows that galaxies twice as far moved twice as far; the same pair is now 2d apart. (c) Time "
       "2, seen from B: the same doubled grid, with B in place and the arrows growing with the distance from B. "
       "Under panel (b): v is proportional to d.")


@figure("a1-12-grid", size=(FULL, 2.5), alt=ALT)
def grid(c):
    o = OFF["a"]
    for p in GRID:
        c.point(o + p, color="ink", r=1.5)
    for name, q in (("A", A), ("B", B)):
        c.point(o + q, color="accent", r=2.2, label=name, pos="below left")
    c.path([o + A + (0.15, 0.32), o + A + (0.85, 0.32)], color="accent", width=style.CTRL, arrow="<->")
    c.label(o + A + (0.5, 0.32), "d", pos="above", gap=1, color="accent")
    for key, old, new, fix in (("b", GRID, FROM_A, A), ("c", GRID, FROM_B, B)):
        o = OFF[key]
        for p, q in zip(old, new):
            c.point(o + p, color="muted", hollow=True, r=1.3)
            if np.linalg.norm(q - p) > 1e-9:
                c.arrow(o + p, o + q, color="muted", width=style.CONSTR)
            c.point(o + q, color="ink", r=1.5)
        for name, q in (("A", A), ("B", B)):
            qq = fix + GROWTH * (q - fix)
            c.point(o + qq, color="accent", r=2.2, label=name, pos="below left")
    o = OFF["b"]
    y = A[1] + 0.35
    c.path([o + (A[0] + 0.15, y), o + (A[0] + 1.85, y)], color="accent", width=style.CTRL, arrow="<->")
    c.label(o + (A[0] + 1.0, y), "2d", pos="above", gap=1, color="accent")
    top = 6.7
    c.text((2.0, top), "(a) time 1", pos="above", gap=0)
    c.text((OFF["b"][0] + 2.0, top), "(b) time 2, seen from A", pos="above", gap=0)
    c.text((OFF["c"][0] + 4.0, top), "(c) time 2, seen from B", pos="above", gap=0)
    c.label((OFF["b"][0] + 2.0, -2.45), r"v \propto d", pos="below", gap=0)
