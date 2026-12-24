"""T1, front matter, fig:t1-chapter-graph. The three parts of T1, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a
chapter of Q uses a chapter of P, and the arrows form no cycle.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Temperature and energy", ["1 Temperature", "2 The ideal gas", "3 Heat and work",
                                               "4 Heat capacity, latent heat", "5 Heat transfer"]),
    "II": ("Part II", "The second law", ["6 Engines", "7 The second law", "8 Entropy", "9 Fridges and heat pumps"]),
    "III": ("Part III", "Thermodynamic potentials", ["10 Free energies", "11 Maxwell relations", "12 Phase equilibria",
                                                     "13 Real gases", "14 A first look at statistics"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/T1.md, section 5).
USES = {2: [1], 3: [2], 4: [3], 5: [4], 6: [3, 4], 7: [6], 8: [7], 9: [8], 10: [8], 11: [10], 12: [10, 11],
        13: [11], 14: [2, 8]}
assert sorted(PART_OF) == list(range(1, 15)) and set(USES) == set(range(2, 15))
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III")])
ORDER = ["I", "II", "III"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters

W, LINE, TOP, GAP = 6.1, 0.62, 1.5, 0.55
X = {p: i * (W + GAP) for i, p in enumerate(ORDER)}


def height(p):
    return TOP + LINE * len(PARTS[p][2]) + 0.2


H = max(height(p) for p in PARTS)
BOX = {p: (X[p], 0.0, X[p] + W, H) for p in PARTS}

ALT = ("Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. "
       "Part I Temperature and energy, with Chapters 1 to 5, is on the left, Part II The second law, with Chapters 6 "
       "to 9, in the middle, and Part III Thermodynamic potentials, with Chapters 10 to 14, on the right. Arrows go "
       "from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III.")


@figure("t1-front-chapter-graph", size=(FULL, 2.4), alt=ALT)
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
