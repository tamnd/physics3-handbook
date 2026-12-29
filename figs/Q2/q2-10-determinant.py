"""Q2, Chapter 10, fig:idp-determinant. The six terms of a determinant with three rows, with their signs.
"""

from itertools import permutations

from phb.figlib import FULL, figure, style

ALT = ("Six squares of three rows a, b, c and three columns 1, 2, 3. Each has three dots, one in each row and one in each column. The "
       "first three have a plus sign and red dots: a b c, b c a and c a b, read along the columns. The last three have a minus "
       "sign and black dots: b a c, a c b and c b a.")


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


TERMS = sorted(permutations(range(3)), key=lambda p: (-sign(p), p))
assert [sign(p) for p in TERMS] == [1, 1, 1, -1, -1, -1] and TERMS[0] == (0, 1, 2)
STEP, U = 2.35, 0.48


@figure("q2-10-determinant", size=(FULL, 1.35), alt=ALT)
def determinant(c):
    for k, p in enumerate(TERMS):
        x = k * STEP
        color = "accent" if sign(p) > 0 else "ink"
        for i in range(4):
            c.segment((x + i * U, 0), (x + i * U, 3 * U), color="muted", width=style.CTRL)
            c.segment((x, i * U), (x + 3 * U, i * U), color="muted", width=style.CTRL)
        for col, r in enumerate(p):
            c.point((x + (col + 0.5) * U, (2.5 - r) * U), color=color, r=2.8)
            c.label((x + (col + 0.5) * U, 3 * U), str(col + 1), pos="above", size="footnotesize", gap=2.5)
            if k == 0:
                c.label((x, (2.5 - col) * U), "abc"[col], pos="left", size="footnotesize", gap=3)
        c.label((x + 1.5 * U, 0), "+" if sign(p) > 0 else "-", pos="below", gap=4, color=color)
