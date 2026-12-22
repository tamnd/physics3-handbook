"""F4, front matter, fig:f4-chapter-graph. The four parts of F4, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below (docs/plan/volumes/F4.md): there is an arrow from part P to
part Q exactly when a chapter of Q uses a chapter of P, and each chapter uses only earlier chapters. Part IV uses no
chapter of F4, only F3.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Complex methods", ["1 Analytic functions", "2 Contour integration"]),
    "II": ("Part II", "Transforms", ["3 The Fourier transform", "4 The Dirac delta", "5 The Laplace transform"]),
    "III": ("Part III", "Partial differential equations", ["6 The equations of physics", "7 Separation of variables",
                                                           "8 Sturm-Liouville problems",
                                                           "9 Legendre polynomials and spherical harmonics",
                                                           "10 Bessel functions", "11 Green's functions"]),
    "IV": ("Part IV", "Tensors and variations", ["12 Cartesian tensors", "13 The calculus of variations"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters of F4 that each chapter uses, from the plan of the volume; every chapter also uses F3.
USES = {2: [1], 3: [2], 4: [3], 5: [2, 4], 7: [6], 8: [7], 9: [7, 8], 10: [3, 7, 8], 11: [2, 4, 5, 7, 8]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III")])
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters
assert not any(PART_OF[c] == "IV" for c in USES)                   # Part IV uses only F3

LINE, TOP, GAP = 0.62, 0.95, 0.45
XL, WL = 0.0, 7.2          # Parts I and II on the left, one above the other
XR, WR = 8.6, 11.0         # Parts III and IV on the right, one above the other


def height(p):
    return TOP + LINE * (len(PARTS[p][2]) + 1) + 0.15     # the name of the part, then one line for each chapter


H = max(height("I") + height("II"), height("III") + height("IV")) + GAP
BOX = {}
for left, right, x, w in (("I", "II", XL, WL), ("III", "IV", XR, WR)):
    BOX[left] = (x, H - height(left), x + w, H)
    BOX[right] = (x, H - height(left) - GAP - height(right), x + w, H - height(left) - GAP)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. On the left, "
       "one above the other, are Part I Complex methods, with Chapters 1 and 2, and Part II Transforms, with "
       "Chapters 3 to 5. On the right, one above the other, are Part III Partial differential equations, with "
       "Chapters 6 to 11, and Part IV Tensors and variations, with Chapters 12 and 13. Arrows go from Part I to Part "
       "II, from Part I to Part III and from Part II to Part III. No arrow goes into Part IV.")


@figure("f4-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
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
    xm = XL + WL / 2
    c.arrow((xm, BOX["I"][1] - gap), (xm, BOX["II"][3] + gap), width=0.6)        # Part I to Part II
    y3 = BOX["III"][1] + 0.5                                                    # near the foot of Part III
    for p, yend in (("I", (BOX["I"][1] + BOX["I"][3]) / 2), ("II", y3)):
        ym = (BOX[p][1] + BOX[p][3]) / 2
        c.arrow((XL + WL + gap, ym), (XR - gap, yend), width=0.6)               # Parts I and II to Part III
