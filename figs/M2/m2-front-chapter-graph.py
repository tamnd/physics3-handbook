"""M2, front matter, fig:m2-chapter-graph. The three parts of M2, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a
chapter of Q uses a chapter of P, and the arrows form no cycle.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Oscillators", ["1 The harmonic oscillator", "2 Damping", "3 Driven oscillations"]),
    "II": ("Part II", "Normal modes", ["4 Two coupled oscillators", "5 Many oscillators", "6 The wave equation"]),
    "III": ("Part III", "Waves", ["7 Travelling waves", "8 Standing waves", "9 Fourier analysis", "10 Dispersion",
                                  "11 Waves in space", "12 Interference"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/M2.md).
USES = {2: [1], 3: [1, 2], 4: [1], 5: [4], 6: [5], 7: [6], 8: [5, 6, 7], 9: [1, 2, 8], 10: [5, 6, 9],
        11: [6, 7, 8], 12: [4, 7, 11]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III")])
ORDER = ["I", "II", "III"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters

W, LINE, TOP, GAP = 5.9, 0.62, 1.5, 0.7   # the title of a part takes two lines
X = {p: i * (W + GAP) for i, p in enumerate(ORDER)}


def height(p):
    return TOP + LINE * len(PARTS[p][2]) + 0.2


H = max(height(p) for p in PARTS)
BOX = {p: (X[p], 0.0, X[p] + W, H) for p in PARTS}

ALT = ("Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. "
       "Part I Oscillators, with Chapters 1 to 3, is on the left, Part II Normal modes, with Chapters 4 to 6, in the "
       "middle, and Part III Waves, with Chapters 7 to 12, on the right. Arrows go from Part I to Part II, from Part "
       "II to Part III, and over the top from Part I to Part III.")


@figure("m2-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    for p, (part, name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.32), part, pos="right", color="accent")
        c.text((x0 + 0.2, y1 - 0.32 - LINE), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    for a, b in (("I", "II"), ("II", "III")):
        y = H / 2
        c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
    # Part I to Part III: over the top of Part II
    xa, xb, top = X["I"] + W / 2, X["III"] + W / 2, H + 0.6
    c.path([(xa, H + gap), (xa, top), (xb, top), (xb, H + gap)], arrow="->", width=0.6)
