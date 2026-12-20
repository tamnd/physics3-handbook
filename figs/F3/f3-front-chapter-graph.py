"""F3, front matter, fig:f3-chapter-graph. The four parts of F3, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below (docs/plan/volumes/F3.md): there is an arrow from part P to
part Q exactly when a chapter of Q uses a chapter of P, and each chapter uses only earlier chapters.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Vectors, series and integrals", ["1 Vectors and complex numbers", "2 Derivatives and series",
                                                      "3 Integrals"]),
    "II": ("Part II", "Vector calculus", ["4 Multiple integrals", "5 Fields and the gradient", "6 Divergence and curl",
                                          "7 Line and surface integrals", "8 Integral theorems",
                                          "9 Curvilinear coordinates"]),
    "III": ("Part III", "Linear algebra", ["10 Matrices and linear systems", "11 Eigenvalues"]),
    "IV": ("Part IV", "Differential equations and Fourier series", ["12 First-order equations",
                                                                     "13 Second-order equations",
                                                                     "14 Fourier series"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the plan of the volume.
USES = {2: [1], 3: [2], 4: [3], 5: [2, 4], 6: [5], 7: [3, 5, 6], 8: [6, 7], 9: [4, 5, 6], 10: [1], 11: [1, 10],
        12: [2, 3], 13: [1, 12], 14: [1, 3, 13]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("I", "IV")])
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters

LINE, TOP, GAP = 0.62, 0.95, 0.45
XL, WL = 0.0, 7.2          # Part I on the left
XR, WR = 8.6, 9.8          # Parts II, III and IV on the right, one above the other


def height(p):
    return TOP + LINE * (len(PARTS[p][2]) + 1) + 0.15     # the name of the part, then one line for each chapter


RIGHT = ["II", "III", "IV"]
H = sum(height(p) for p in RIGHT) + GAP * (len(RIGHT) - 1)
BOX = {}
y = H
for p in RIGHT:
    BOX[p] = (XR, y - height(p), XR + WR, y)
    y -= height(p) + GAP
BOX["I"] = (XL, H / 2 - height("I") / 2, XL + WL, H / 2 + height("I") / 2)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I "
       "Vectors, series and integrals, with Chapters 1 to 3, is on the left. On the right, one above the other, are "
       "Part II Vector calculus, with Chapters 4 to 9, Part III Linear algebra, with Chapters 10 and 11, and Part IV "
       "Differential equations and Fourier series, with Chapters 12 to 14. An arrow goes from Part I to each of the "
       "other three parts.")


@figure("f3-front-chapter-graph", size=(FULL, 3.6), alt=ALT)
def chapter_graph(c):
    for p, (part, name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.35), part, pos="right", color="accent")
        c.text((x0 + 0.2, y1 - 0.35 - LINE), name, pos="right", color="accent")
        first = y1 - TOP - 0.1 - LINE
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, first - LINE * i), ch, pos="right")
    gap = 0.08
    xa = BOX["I"][2] + gap
    for p in RIGHT:
        y0, y1 = BOX[p][1], BOX[p][3]
        c.arrow((xa, H / 2), (XR - gap, (y0 + y1) / 2), width=0.6)
