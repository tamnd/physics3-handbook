"""A1, front matter, fig:a1-chapter-graph. The three parts of A1, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a
chapter of Q uses a chapter of P, and the arrows form no cycle. It also checks that each reading path of the front
matter is closed: a chapter on a path uses only chapters on the same path.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "The Solar System", ["1 The sky from your window", "2 Earth, Moon and Sun",
                                         "3 Planets, Kepler's laws", "4 Light and telescopes", "5 Spectra"]),
    "II": ("Part II", "Stars", ["6 Distances to the stars", "7 The Sun as a star", "8 The HR diagram",
                                "9 How stars die"]),
    "III": ("Part III", "The universe", ["10 The Milky Way", "11 Galaxies, Hubble law", "12 The Big Bang",
                                         "13 Planets of other stars"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/A1.md, section 4). Chapter 4
# starts with light and needs from Chapters 1 to 3 only the angle on the sky, which it recalls.
USES = {2: [1], 3: [1, 2], 4: [], 5: [4], 6: [4, 5], 7: [4, 5, 6], 8: [4, 5, 6, 7], 9: [7, 8], 10: [4, 6],
        11: [5, 6, 10], 12: [5, 11], 13: [3, 4, 5]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III")])
ORDER = ["I", "II", "III"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward
# The reading paths of the front matter
PATHS = {"Solar System": [1, 2, 3, 4], "stars": [4, 5, 6, 7, 8, 9], "cosmology": [4, 5, 6, 10, 11, 12],
         "planets": [1, 2, 3, 4, 5, 13]}
assert all(set(USES.get(c, [])) <= set(path) for path in PATHS.values() for c in path)

W, LINE, TOP, GAP = 6.0, 0.62, 1.5, 0.55  # the title of a part takes two lines
X = {p: i * (W + GAP) for i, p in enumerate(ORDER)}


def height(p):
    return TOP + LINE * len(PARTS[p][2]) + 0.2


H = max(height(p) for p in PARTS)
BOX = {p: (X[p], 0.0, X[p] + W, H) for p in PARTS}

ALT = ("Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. "
       "Part I The Solar System is on the left, Part II Stars in the middle, Part III The universe on the right. "
       "Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III.")


@figure("a1-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
