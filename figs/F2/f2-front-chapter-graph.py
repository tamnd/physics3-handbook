"""F2, front matter, fig:f2-chapter-graph. The four parts of F2, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below (docs/plan/volumes/F2.md): there is an arrow from part P to
part Q exactly when a chapter of Q uses a chapter of P, and each chapter uses only earlier chapters.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Measurements and their uncertainty", [["1 Why measure"], ["2 Reading an instrument"],
                                                           ["3 Repeated measurements"], ["4 Distributions"]]),
    "II": ("Part II", "The GUM method", [["5 The uncertainty budget"], ["6 Propagation of uncertainty"],
                                         ["7 Correlation"]]),
    "III": ("Part III", "Data and models", [["8 Combining measurements"], ["9 Fitting a straight line"],
                                            ["10 Goodness of fit"], ["11 Monte Carlo propagation"]]),
    "IV": ("Part IV", "Results in the world", [["12 Systematic errors and", "the history of constants"],
                                               ["13 Reporting a result"]]),
}
PART_OF = {int(ch[0].split()[0]): p for p, (_, _, chs) in PARTS.items() for ch in chs}
# The chapters that each chapter uses, from the plan of the volume.
USES = {2: [1], 3: [2], 4: [3], 5: [2, 3, 4], 6: [5], 7: [6], 8: [6], 9: [8], 10: [9], 11: [4, 6], 12: [8, 10],
        13: [7, 11, 12]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III"), ("II", "IV"), ("III", "IV")])
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters
assert sorted(PART_OF) == list(range(1, 14))

LINE, PAD = 0.2, 0.12      # inches: one line of 9 pt type, and the margin inside a box
W, GAPX, GAPY = 2.35, 0.6, 0.42


def lines(p):
    return 2 + sum(len(ch) for ch in PARTS[p][2])      # the name of the part in two lines, then the chapters


ROWS = [("I", "II"), ("III", "IV")]
HROW = [max(lines(a), lines(b)) * LINE + 2 * PAD for a, b in ROWS]
H = sum(HROW) + GAPY
BOX = {}
for r, (a, b) in enumerate(ROWS):
    y1 = H - sum(HROW[:r]) - GAPY * r
    y0 = y1 - HROW[r]
    BOX[a] = (0.0, y0, W, y1)
    BOX[b] = (W + GAPX, y0, 2 * W + GAPX, y1)

ALT = ("Four rounded boxes in two rows, one for each part of the book, with the numbers and titles of its chapters. "
       "Part I Measurements and their uncertainty, with Chapters 1 to 4, is at the top left, and Part II The GUM "
       "method, with Chapters 5 to 7, at the top right. Part III Data and models, with Chapters 8 to 11, is at the "
       "bottom left, and Part IV Results in the world, with Chapters 12 and 13, at the bottom right. Arrows go from "
       "Part I to Part II and to Part III, from Part II to Part III and to Part IV, and from Part III to Part IV.")


@figure("f2-front-chapter-graph", size=(FULL, 3.3), alt=ALT)
def chapter_graph(c):
    for p, (part, name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.08, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        y = y1 - PAD - LINE / 2
        c.text((x0 + 0.1, y), part, pos="right", color="accent")
        c.text((x0 + 0.1, y - LINE), name, pos="right", color="accent")
        y -= 2 * LINE
        for ch in chapters:
            for k, words in enumerate(ch):
                c.text((x0 + 0.1 + (0.18 if k else 0.0), y), words, pos="right")
                y -= LINE
    g = 0.06

    def mid(p, side):
        x0, y0, x1, y1 = BOX[p]
        return {"right": (x1 + g, (y0 + y1) / 2), "left": (x0 - g, (y0 + y1) / 2),
                "bottom": ((x0 + x1) / 2, y0 - g), "top": ((x0 + x1) / 2, y1 + g)}[side]

    c.arrow(mid("I", "right"), mid("II", "left"), width=0.6)
    c.arrow(mid("III", "right"), mid("IV", "left"), width=0.6)
    c.arrow(mid("I", "bottom"), mid("III", "top"), width=0.6)
    c.arrow(mid("II", "bottom"), mid("IV", "top"), width=0.6)
    c.arrow((BOX["II"][0] + 0.25, BOX["II"][1] - g), (BOX["III"][2] - 0.25, BOX["III"][3] + g), width=0.6)
