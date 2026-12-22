"""F2, Chapter 7, fig:cov-exr-matrix (exr:cov-not-a-matrix). The matrix of correlation coefficients that the report of
the exercise gives, as a grid of three by three cells with the row and column numbers 1, 2, 3 outside it: 1 on the
diagonal, 0.9 for the pairs (1, 2) and (2, 3), -0.9 for the pair (1, 3). Positive cells are shaded dark and
negative cells light. The entries come from _f2_07 (_R3); the asserts check the pattern. No result is drawn.
"""

from _f2_07 import _R3

from phb.figlib import figure, style, tint

assert all(_R3[i][j] == _R3[j][i] for i in range(3) for j in range(3))
assert [_R3[i][i] for i in range(3)] == [1, 1, 1] and (_R3[0][1], _R3[1][2], _R3[0][2]) == (0.9, 0.9, -0.9)

S = 0.62  # the side of a cell

ALT = ("A grid of three by three square cells, with the numbers 1, 2 and 3 above the columns and to the left of the "
       "rows. The diagonal cells hold 1. The cells for the pairs 1 and 2, and 2 and 3, hold 0.9, and the cells for "
       "the pair 1 and 3 hold minus 0.9. The cells with positive numbers are shaded dark and the two cells with "
       "minus 0.9 light.")


def text(v):
    return "1" if v == 1 else ("-0.9" if v < 0 else "0.9")


@figure("f2-07-exr-matrix", size=(2.9, 2.3), alt=ALT)
def exr_matrix(c):
    for i in range(3):
        for j in range(3):
            v = _R3[i][j]
            x0, y0 = j * S, (2 - i) * S
            c.polygon([(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)], color="ink", width=style.CTRL,
                      fill=tint("accent", 0.45) if v > 0 else tint("accent", 0.9))
            c.label((x0 + S / 2, y0 + S / 2), text(v), pos="center")
        c.label((i * S + S / 2, 3 * S), str(i + 1), pos="above", gap=3)
        c.label((0, (2 - i) * S + S / 2), str(i + 1), pos="left", gap=4)
