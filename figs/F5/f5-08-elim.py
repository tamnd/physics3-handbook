"""F5, Chapter 8, fig:lin-elim. The pattern of nonzero entries of the reduced DC matrix of the 14-bus grid and of
its triangular factors, in two orders of the buses.

The matrix B has rows and columns for buses 2 to 14, with bus 1 fixed (pattern of _f5_08, from the branches of the
case file). (a) B itself: 49 of its 169 entries are not zero, drawn as ink squares. (b) The pattern of L + U from
elimination in the order of the bus numbers, without row exchanges, which B does not need: the 49 entries of B in ink
and the 44 entries that elimination fills in, in the accent. (c) The same after reordering the buses by the greedy
minimum degree rule (min_degree of _f5_08), which eliminates first a bus with the fewest neighbours left: the order
of the buses is 8, 3, 2, 5, 7, 4, 10, 11, 9, 12, 6, 13, 14, and 8 entries are filled in.
"""

from _f5_08 import fill, min_degree, pattern, read_grid

from phb.figlib import FULL, figure, style

BR = read_grid()[0]
NZ = pattern(BR)
N = len(NZ)
NAT = fill(NZ, list(range(N)))
ORDER = min_degree(NZ)
MD = fill(NZ, ORDER)
assert sum(map(sum, NZ)) == 49
assert sum(map(sum, NAT)) - 49 == 44 and sum(map(sum, MD)) - 49 == 8
assert [v + 2 for v in ORDER] == [8, 3, 2, 5, 7, 4, 10, 11, 9, 12, 6, 13, 14]

ALT = ("Three square grids of 13 rows and 13 columns, each cell either empty or a filled square. Left: 49 ink "
       "squares, along the whole diagonal and scattered in a pattern that is the same on both sides of it. Middle: "
       "the same 49 ink squares and 44 accent squares that fill most of the space between the diagonal and the "
       "outer ink squares, in the lower right part of the grid. Right: 49 ink squares in another arrangement, most "
       "of them gathered towards the lower right corner, and only 8 accent squares, all in the last few rows and "
       "columns.")


def draw(c, base, filled=None, order=None):
    s = 1.0
    c.polygon([(0, 0), (N * s, 0), (N * s, -N * s), (0, -N * s)], color="muted", width=style.CONSTR)
    for i in range(N):
        for j in range(N):
            oi, oj = (order[i], order[j]) if order else (i, j)
            if base[oi][oj]:
                col = "ink"
            elif filled is not None and filled[i][j]:
                col = "accent"
            else:
                continue
            x, y = j * s + 0.1, -i * s - 0.1
            c.polygon([(x, y), (x + 0.8, y), (x + 0.8, y - 0.8), (x, y - 0.8)], fill=col, color=None)


@figure("f5-08-elim", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def elim_fig(a, b, c):
    draw(a, NZ)
    a.caption = "the matrix: 49 entries"
    draw(b, NZ, NAT)
    b.caption = "bus order: 44 filled"
    draw(c, NZ, MD, ORDER)
    c.caption = "fewest first: 8 filled"
