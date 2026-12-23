"""F4, Chapter 6, fig:pde-exr-jacobi. A plate on a grid of four intervals, to relax by hand (exr:pde-jacobi-hand).

A square plate with the top edge at 100 C and the other three at 0 C, on a grid of 4 x 4 intervals: the three
inner points of the top edge carry 100, the other edge points 0 (the corners are not used by the five-point rule,
hollow). The nine inner points are named a, b, a / c, d, c / e, f, e by the mirror symmetry (accent).
"""

from phb.figlib import WIDE, figure, style

N = 4

ALT = ("A square grid of five by five points. The three middle points of the top edge are marked 100, the middle "
       "points of the other three edges are marked 0, and the four corners are hollow. The nine inner points are "
       "coloured and named row by row from the top: a, b, a; c, d, c; e, f, e.")

NAMES = {(1, 3): "a", (2, 3): "b", (3, 3): "a", (1, 2): "c", (2, 2): "d", (3, 2): "c",
         (1, 1): "e", (2, 1): "f", (3, 1): "e"}


@figure("f4-06-exr-jacobi", size=(WIDE, 1.9), alt=ALT)
def exr_jacobi(c):
    c.view(-0.9, 4.9, -0.7, 4.7)
    for k in range(N + 1):
        c.path([(k, 0), (k, N)], color="muted", width=style.GRID)
        c.path([(0, k), (N, k)], color="muted", width=style.GRID)
    for i in range(N + 1):
        for j in range(N + 1):
            if (i, j) in NAMES:
                c.point((i, j), r=2.0, color="accent")
                c.label((i, j), NAMES[(i, j)], pos="above right", size="small", gap=2, color="accent")
            elif i in (0, N) and j in (0, N):
                c.point((i, j), r=1.8, hollow=True)
            else:
                c.point((i, j), r=1.6)
    for i in (1, 2, 3):
        c.label((i, N), "100", pos="above", size="small", gap=4)
        c.label((i, 0), "0", pos="below", size="small", gap=4)
        c.label((0, i), "0", pos="left", size="small", gap=4)
        c.label((N, i), "0", pos="right", size="small", gap=4)
