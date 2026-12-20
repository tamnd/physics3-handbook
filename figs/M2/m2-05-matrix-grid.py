"""M2, Chapter 5, fig:chn-matrix-grid. The stiffness matrix K/kappa of a chain of 8 blocks with fixed ends
(eq:chn-stiffness): 2 on the diagonal, -1 next to it, 0 elsewhere (left empty). Row 4 is outlined: it gives the force
on block 4, kappa(y_3 - 2 y_4 + y_5)."""

from phb.figlib import FULL, figure, style, tint

ALT = ("A grid of 8 by 8 squares, with the numbers 1 to 8 for the rows on the left and for the columns at the top. "
       "The squares on the diagonal hold 2 and are shaded. The squares just left and just right of the diagonal hold "
       "minus 1. All the other squares are empty. Row 4 is outlined, with minus 1, 2 and minus 1 in the columns 3, "
       "4 and 5.")

N = 8


@figure("m2-05-matrix-grid", size=(FULL * 0.6, 2.75), alt=ALT)
def matrix_grid(c):
    s = 0.4
    for i in range(N):
        for j in range(N):
            x0, y0 = j * s, (N - 1 - i) * s
            sq = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
            fill = tint("muted", 0.75) if i == j else (tint("muted", 0.9) if abs(i - j) == 1 else None)
            c.path(sq, color="muted", width=style.GRID, closed=True, fill=fill)
            if i == j:
                c.label((x0 + s / 2, y0 + s / 2), "2", pos="center", size="footnotesize")
            elif abs(i - j) == 1:
                c.label((x0 + s / 2, y0 + s / 2), "-1", pos="center", size="footnotesize")
        c.label((-0.05, (N - 1 - i) * s + s / 2), str(i + 1), pos="left", size="footnotesize", color="mutedtext")
        c.label((i * s + s / 2, N * s + 0.05), str(i + 1), pos="above", size="footnotesize", color="mutedtext")
    r = 3
    y0 = (N - 1 - r) * s
    c.path([(0, y0), (N * s, y0), (N * s, y0 + s), (0, y0 + s)], color="accent", width=1.2, closed=True)
    c.text((N * s + 0.1, y0 + s / 2), "row 4", pos="right", size="footnotesize", color="accent")
