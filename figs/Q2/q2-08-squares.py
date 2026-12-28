"""Q2, Chapter 8, fig:hyd-squares. The states of the levels n = 1 to 4 as cells, one border for each l.
"""

from phb.figlib import FULL, figure, style

FILL = [None, "accent!22", "accent!45", "accent!70"]
ALT = ("Four squares of cells side by side, with 1, 4, 9 and 16 cells. In each square the cell at the lower left is white. Around it lies a light red border of "
       "3 cells, then a stronger one of 5 cells and then a dark one of 7 cells. The letters s, p, d and f stand on the diagonal.")
assert all(sum(1 for i in range(n) for j in range(n) if max(i, j) == l) == 2 * l + 1 for n in range(1, 5) for l in range(n))


@figure("q2-08-squares", size=(FULL, 2.0), alt=ALT)
def squares(c):
    x = 0.0
    for n in range(1, 5):
        for i in range(n):
            for j in range(n):
                k = max(i, j)
                c.polygon([(x + i, j), (x + i + 1, j), (x + i + 1, j + 1), (x + i, j + 1)], color="ink", width=style.CTRL, fill=FILL[k])
        for k in range(n):
            c.text((x + k + 0.5, k + 0.5), "spdf"[k], size="footnotesize", color="ink" if k < 3 else "white")
        c.label((x + n / 2, 0), f"n = {n}", pos="below", size="footnotesize", gap=4)
        c.label((x + n / 2, -0.52), ["1", "1 + 3", "1 + 3 + 5", "1 + 3 + 5 + 7"][n - 1], pos="below", size="footnotesize", gap=4)
        x += n + 1.5
