"""F1, front matter, fig:f1-chapter-graph. The twelve chapters of F1, their parts, and the chapters that each one uses.

An arrow from one chapter to another says that the second chapter uses the first. The table USES is the order of the
plan of the volume (docs/plan/volumes/F1.md, section 5). The program draws only the arrows that are not implied by a
path of other arrows, and checks that each chapter uses only earlier chapters, and that each arrow goes down one row or to the
next box in a row, so that no arrow passes through a box.
"""

from phb.figlib import FULL, figure, tint

TITLES = {
    1: ("1 Fermi", "problems"), 2: ("2 Orders of", "magnitude in", "nature"), 3: ("3 Units and", "dimensions"),
    4: ("4 Dimensional", "analysis"), 5: ("5 The", "Buckingham pi", "theorem"), 6: ("6 Similarity", "and models"),
    7: ("7 Scaling laws",), 8: ("8 Scaling in", "biology"), 9: ("9 Power laws", "in data"),
    10: ("10 Self-similar", "solutions"), 11: ("11 Estimation", "with physics"), 12: ("12 Checking", "answers"),
}
PARTS = [("Part I Estimation", "series1", [1, 2]), ("Part II Dimensions", "series2", [3, 4, 5, 6]),
         ("Part III Scaling", "series3", [7, 8, 9, 10]), ("Part IV Estimates at work", "series4", [11, 12])]
COLOUR = {n: col for _, col, chs in PARTS for n in chs}
# The chapters that each chapter uses, from the plan of the volume.
USES = {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [4], 8: [7], 9: [2, 7], 10: [5], 11: [5, 7], 12: [4]}
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters
assert sorted(COLOUR) == list(range(1, 13))


def reach(a, b):
    """Whether chapter b uses chapter a through a path of USES."""
    todo, seen = [b], set()
    while todo:
        c = todo.pop()
        for u in USES.get(c, []):
            if u == a:
                return True
            if u not in seen:
                seen.add(u)
                todo.append(u)
    return False


# the arrows that no longer path implies (9 uses 2 through 7, 4 and 3)
ARROWS = [(u, c) for c, us in USES.items() for u in us
          if not any(reach(u, v) for v in us if v != u)]
assert sorted(ARROWS) == sorted([(1, 2), (2, 3), (3, 4), (4, 5), (4, 7), (4, 12), (5, 6), (5, 10), (5, 11),
                                 (7, 8), (7, 9), (7, 11)])

PITCH, W, H, ROWGAP, LINE = 4.6, 3.9, 2.0, 1.5, 0.52
# (row, column) of each chapter: row 0 is the top
PLACE = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (0, 3), 12: (1, 0), 5: (1, 1), 11: (1, 2), 7: (1, 3),
         6: (2, 0), 10: (2, 1), 8: (2, 2), 9: (2, 3)}
for u, c in ARROWS:
    (ru, cu), (rc, cc) = PLACE[u], PLACE[c]
    assert rc == ru + 1 or (rc == ru and abs(cc - cu) == 1), (u, c)    # down one row, or to a neighbour in a row


def box(n):
    r, k = PLACE[n]
    x0 = k * PITCH
    y1 = -r * (H + ROWGAP)
    return x0, y1 - H, x0 + W, y1


ALT = ("Twelve rounded boxes in three rows, one for each chapter, with its number and title. The fill of each box "
       "gives its part, as the legend under the boxes shows: Part I Estimation, Part II Dimensions, Part III Scaling "
       "and Part IV Estimates at work. The top row holds Chapters 1, 2, 3 and 4, with an arrow from each one to the "
       "next. Arrows go from Chapter 4 down to Chapters 12, 5 and 7 in the middle row. In the middle row, arrows from "
       "Chapters 5 and 7 point to Chapter 11, which is between them. Arrows go from Chapter 5 down to Chapters 6 and "
       "10, and from Chapter 7 down to Chapters 8 and 9, in the bottom row.")


@figure("f1-front-chapter-graph", size=(FULL, 3.3), alt=ALT)
def chapter_graph(c):
    for n, lines in TITLES.items():
        x0, y0, x1, y1 = box(n)
        c.rounded_rect(x0, y0, x1, y1, 0.2, color=COLOUR[n], width=0.6, fill=tint(COLOUR[n], 0.85))
        ym = (y0 + y1) / 2
        for i, words in enumerate(lines):
            c.text((x0 + 0.25, ym + LINE * ((len(lines) - 1) / 2 - i)), words, pos="right")
    gap = 0.1
    for u, v in ARROWS:
        ux0, uy0, ux1, uy1 = box(u)
        vx0, vy0, vx1, vy1 = box(v)
        if PLACE[u][0] == PLACE[v][0]:          # along a row
            ym = (uy0 + uy1) / 2
            if vx0 > ux1:
                c.arrow((ux1 + gap, ym), (vx0 - gap, ym), width=0.6)
            else:
                c.arrow((ux0 - gap, ym), (vx1 + gap, ym), width=0.6)
        else:                                   # down a row: from the bottom of u to the top of v
            xs = (ux0 + ux1) / 2 + 0.35 * (PLACE[v][1] - PLACE[u][1])
            xe = (vx0 + vx1) / 2
            c.arrow((xs, uy0 - gap), (xe, vy1 + gap), width=0.6)
    # the legend, in two rows under the boxes
    yl = -3 * H - 2 * ROWGAP - 0.9
    for i, (name, col, _) in enumerate(PARTS):
        x = (i % 2) * 2 * PITCH + 0.3 * PITCH
        y = yl - (i // 2) * 0.75
        c.rounded_rect(x, y - 0.22, x + 0.6, y + 0.22, 0.08, color=col, width=0.6, fill=tint(col, 0.85))
        c.text((x + 0.85, y), name, pos="right")
