"""Q2, Chapter 10, fig:idp-table. The long form of the table of the elements, with its blocks.
"""

from phb.figlib import FULL, figure, style

W, H = 0.33, 0.56
AT = {"s": 0, "f": 2, "d": 16, "p": 26}
SHADE = {"s": 0.62, "f": 0.93, "d": 0.86, "p": 0.76}
ROWS = {1: "s", 2: "sp", 3: "sp", 4: "sdp", 5: "sdp", 6: "sfdp", 7: "sfdp"}
PLACES = {"s": 2, "p": 6, "d": 10, "f": 14}
ENDS, _z = [], 0
for _n, _r in ROWS.items():
    _z += sum(PLACES[b] for b in _r)
    ENDS.append(_z)
assert ENDS == [2, 10, 18, 36, 54, 86, 118]
ALT = ("Seven rows of blocks. The block s, two cells wide, stands on the left in every row. The block p, six cells wide, stands on the "
       "right from row 2 on. The block d, ten cells wide, joins it on its left from row 4 on, and the block f, fourteen cells "
       "wide, stands between s and d in rows 6 and 7. The rows end with 2, 10, 18, 36, 54, 86 and 118. Helium, number 2, "
       "stands alone at the right end of row 1 in the shade of the block s.")


@figure("q2-10-table", size=(FULL, 2.3), alt=ALT)
def table(c):
    z = 1

    def cells(row, x, n, block, first):
        y = -row * H
        box = [(x * W, y), ((x + n) * W, y), ((x + n) * W, y + H), (x * W, y + H)]
        c.region(box, color="accent" if block == "s" else "ink", k=SHADE[block])
        c.path(box, color="ink", width=style.CTRL, closed=True)
        if block == "s":
            for i in range(n):
                c.path([(x * W + i * W, y), (x * W + i * W, y + H)], color="ink", width=style.CTRL)
                c.text(((x + i + 0.5) * W, y + H / 2), str(first + i), pos="center", size="footnotesize", tick=True)
            return
        c.text((x * W, y + H / 2), str(first), pos="right", gap=1.2)
        if n > 1:
            c.text(((x + n) * W, y + H / 2), str(first + n - 1), pos="left", gap=1.2)

    for row, blocks in ROWS.items():
        c.text((0, (0.5 - row) * H), str(row), pos="left", color="muted", gap=8)
        for b in blocks:
            if row == 1:
                cells(1, 0, 1, "s", 1)
                cells(1, 31, 1, "s", 2)
            else:
                cells(row, AT[b], PLACES[b], b, z)
            z += PLACES[b]
    for b, row in (("s", 2), ("f", 6), ("d", 4), ("p", 2)):
        c.text(((AT[b] + PLACES[b] / 2) * W + (0.35 if b == "s" else 0), (1 - row) * H), b, pos="above", gap=3)
