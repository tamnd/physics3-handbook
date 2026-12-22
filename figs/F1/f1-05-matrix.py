"""F1, Chapter 5, fig:bpi-matrix. The dimension matrix of the pendulum: one column for each of T, L, m, g and theta0,
one row for each of L, M and T. Under it, two exponent vectors that the matrix sends to zero, aligned with the
columns, and the groups that they give, T^2 g/L and theta0. The rank, 3, is marked at the right of the matrix.
"""

from phb.figlib import FULL, figure, style

VARS = ["T", "L", "m", "g", r"\theta_0"]
ROWS = [(r"\mathsf{L}", (0, 1, 0, 1, 0)), (r"\mathsf{M}", (0, 0, 1, 0, 0)), (r"\mathsf{T}", (1, 0, 0, -2, 0))]
VECS = [(r"\mathbf{x}_1", (2, -1, 0, 1, 0), r"\Pi_1 = T^{2} g/L"), (r"\mathbf{x}_2", (0, 0, 0, 0, 1),
        r"\Pi_2 = \theta_0")]
X0, DX = 1.0, 0.5
XS = [X0 + DX * i for i in range(5)]
for _, v, _ in VECS:
    for _, row in ROWS:
        assert sum(a * b for a, b in zip(row, v)) == 0

ALT = ("A table of numbers in brackets with five columns headed T, L, m, g and theta zero, and three rows marked L, "
       "M and T in upright letters. The row L reads 0, 1, 0, 1, 0; the row M reads 0, 0, 1, 0, 0; the row T reads "
       "1, 0, 0, minus 2, 0. A brace at the right of the brackets is marked r = 3. Under a line, in the accent, two "
       "rows of exponents in the same columns: x one reads 2, minus 1, 0, 1, 0, with Pi one = T squared g over L at "
       "its right, and x two reads 0, 0, 0, 0, 1, with Pi two = theta zero at its right.")


def num(c, p, v, color="ink"):
    c.label(p, str(v), pos="center", gap=0, color=color)


@figure("f1-05-matrix", size=(FULL, 2.2), alt=ALT)
def matrix(c):
    top, step = 1.75, 0.3
    for x, v in zip(XS, VARS):
        c.label((x, top + 0.28), v, pos="center", gap=0)
    for i, (name, row) in enumerate(ROWS):
        y = top - step * i
        c.label((X0 - 0.45, y), name, pos="center", gap=0, color="mutedtext")
        for x, v in zip(XS, row):
            num(c, (x, y), v)
    yb, yt = top - 2 * step - 0.15, top + 0.15
    for xb, s in ((XS[0] - 0.22, 1), (XS[-1] + 0.22, -1)):
        c.path([(xb + s * 0.07, yt), (xb, yt), (xb, yb), (xb + s * 0.07, yb)], color="ink", width=0.7)
    c.brace((XS[-1] + 0.35, yt), (XS[-1] + 0.35, yb), label="r = 3")
    c.path([(X0 - 0.6, 0.83), (XS[-1] + 0.3, 0.83)], color="muted", width=style.CTRL)
    for j, (name, vec, group) in enumerate(VECS):
        y = 0.55 - 0.32 * j
        c.label((X0 - 0.45, y), name, pos="center", gap=0, color="accent")
        for x, v in zip(XS, vec):
            num(c, (x, y), v, color="accent")
        c.label((XS[-1] + 0.45, y), group, pos="right", gap=0)
