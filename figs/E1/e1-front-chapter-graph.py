"""E1, front matter, fig:e1-chapter-graph. The three parts of E1, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a
chapter of Q uses a chapter of P, and the arrows form no cycle.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Electrostatics", ["1 Charge", "2 The electric field", "3 Gauss's law",
                                        "4 Potential and energy", "5 Capacitors, dielectrics"]),
    "II": ("Part II", "Currents, magnetism", ["6 Current and resistance", "7 The magnetic field",
                                              "8 Sources of the field", "9 Magnetism in matter"]),
    "III": ("Part III", "Induction, waves", ["10 Faraday's law", "11 Inductance and AC", "12 Maxwell's equations",
                                           "13 Electromagnetic waves"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/E1.md).
USES = {2: [1], 3: [2], 4: [2, 3], 5: [3, 4], 6: [4, 5], 7: [2], 8: [3, 7], 9: [8], 10: [6, 8],
        11: [5, 6, 10], 12: [3, 8, 10], 13: [4, 11, 12]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("II", "III")])
ORDER = ["I", "II", "III"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward

W, LINE, TOP, GAP = 5.9, 0.5, 1.25, 0.7   # the title of a part takes two lines
X = {p: i * (W + GAP) for i, p in enumerate(ORDER)}


def height(p):
    return TOP + LINE * len(PARTS[p][2]) + 0.2


H = max(height(p) for p in PARTS)
BOX = {p: (X[p], 0.0, X[p] + W, H) for p in PARTS}

ALT = ("Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. "
       "Part I Electrostatics is on the left, Part II Currents and magnetism in the middle, Part III Induction and "
       "waves on the right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I "
       "to Part III.")


@figure("e1-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
