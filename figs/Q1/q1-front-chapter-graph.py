"""Q1, front matter, fig:q1-chapter-graph. The three parts of Q1, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a
chapter of Q uses a chapter of P, and the arrows form no cycle. It also checks that each reading path of the front
matter is closed: a chapter on a path uses only chapters on the same path.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Light and heat", ["1 The problems of 1900", "2 Light, fast particles", "3 Heat radiation",
                                       "4 Photoelectric effect", "5 X-rays, Compton effect"]),
    "II": ("Part II", "Atoms and nuclei", ["6 The nucleus", "7 Radioactivity", "8 Hydrogen, Bohr model",
                                           "9 Levels in collisions", "10 Space quantization"]),
    "III": ("Part III", "Matter waves", ["11 Matter waves", "12 Wave packets", "13 Schrödinger equation"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
assert sorted(PART_OF) == list(range(1, 14))
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/Q1.md, section 4).
USES = {1: [], 2: [], 3: [1], 4: [3], 5: [2, 4], 6: [2], 7: [2, 6], 8: [4, 6], 9: [8], 10: [8], 11: [2, 4],
        12: [11], 13: [8, 11, 12]}
assert all(u < c for c, us in USES.items() for u in us)
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III")])
ORDER = ["I", "II", "III"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward
# The reading paths of the front matter
PATHS = {"Q2": [1, 2, 3, 4, 6, 8, 11, 12, 13], "astronomy": [1, 2, 3, 4, 6, 7, 8, 10],
         "chemistry": [1, 2, 3, 4, 6, 8, 9, 11, 12, 13], "nuclear": [2, 6, 7]}
assert all(set(USES[c]) <= set(path) for path in PATHS.values() for c in path)

W, LINE, TOP, GAP = 6.0, 0.62, 1.5, 0.55  # the title of a part takes two lines
X = {p: i * (W + GAP) for i, p in enumerate(ORDER)}


def height(p):
    return TOP + LINE * len(PARTS[p][2]) + 0.2


H = max(height(p) for p in PARTS)
BOX = {p: (X[p], 0.0, X[p] + W, H) for p in PARTS}

ALT = ("Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. "
       "Part I Light and heat is on the left, Part II Atoms and nuclei in the middle, Part III Matter waves on the "
       "right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III.")


@figure("q1-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
