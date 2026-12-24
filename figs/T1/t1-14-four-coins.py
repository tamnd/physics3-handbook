"""T1, Chapter 14, fig:stt-four-coins. The 16 microstates of four coins, sorted by the number of heads.

Asserted: the columns hold 1, 4, 6, 4 and 1 rows, the binomial coefficients.
"""

from itertools import combinations

from _t1_14 import coin, ways

from phb.figlib import WIDE, figure, style

COLS = [list(combinations(range(4), n)) for n in range(5)]
assert [len(c) for c in COLS] == [ways(4, n) for n in range(5)] == [1, 4, 6, 4, 1]

ALT = ("Five columns for 0, 1, 2, 3 and 4 heads. Each row of a column is one way in which four coins can land, "
       "drawn as four circles, filled for heads. The columns are 1, 4, 6, 4 and 1 rows high.")


@figure("t1-14-four-coins", size=(WIDE, 2.3), alt=ALT)
def four_coins(c):
    for n, col in enumerate(COLS):
        x = 1.45 * n
        for i, heads in enumerate(col):
            for k in range(4):
                coin(c, (x + 0.28 * k, 0.36 * i), 0.11, k in heads)
        c.label((x + 0.42, -0.3), r"n = %d" % n, pos="below", gap=1)
        c.label((x + 0.42, -0.68), r"\Omega = %d" % len(col), pos="below", gap=1, color="series1")
    c.path([(-0.2, -0.24), (6.84, -0.24)], color="ink", width=style.AXIS)
