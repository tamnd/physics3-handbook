"""S15, front matter, fig:s15-chapter-graph. The three parts of S15 with their chapters, and the five reading paths.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program
checks the arrows against the chapters that each chapter uses (below): every use goes from an earlier chapter to a
later one, no chapter uses a chapter of a later part, and each arrow stands for at least one use. It also checks that
each reading path of the front matter is closed: a chapter on a path uses only chapters on the same path. The uses are
the S15 sections named in "Are you ready?" at the start of each chapter. A long title takes two lines, and the second
line starts under the first word of the title.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Energy", [("1 Forces at an angle",), ("2 Work",), ("3 Kinetic and", "potential energy"),
                               ("4 Conservation", "of energy"), ("5 Power",)]),
    "II": ("Part II", "Momentum", [("6 Impulse",), ("7 Conservation", "of momentum"), ("8 Centre of mass",)]),
    "III": ("Part III", "Rotation", [("9 Torque and", "equilibrium"), ("10 Rotational motion",),
                                     ("11 Moment of inertia",), ("12 Angular momentum",), ("13 Fluids in motion",)]),
}
ORDER = ["I", "II", "III"]
PART_OF = {int(ch[0].split()[0]): p for p, (_, _, chs) in PARTS.items() for ch in chs}
assert sorted(PART_OF) == list(range(1, 14))
# The chapters that each chapter uses: the S15 sections in "Are you ready?" of each chapter.
USES = {2: [1], 3: [2], 4: [2, 3], 5: [2, 3, 4], 6: [2, 3], 7: [3, 6], 8: [7], 9: [1, 8], 10: [1, 9],
        11: [3, 4, 9, 10], 12: [2, 6, 7, 9, 10, 11], 13: [3, 4]}
assert all(u < c for c, us in USES.items() for u in us)            # no cycle: every use goes forward
LINKS = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in LINKS)       # no use goes back to an earlier part
ARROWS = [("I", "II"), ("II", "III"), ("I", "III")]
assert set(ARROWS) == LINKS
# The reading paths of the front matter
PATHS = [("Energy", [1, 2, 3, 4, 5]), ("Momentum", [1, 2, 3, 6, 7, 8]),
         ("Rotation", [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12]), ("Fluids", [1, 2, 3, 4, 13]),
         ("Full path", list(range(1, 14)))]
assert all(set(USES.get(c, [])) <= set(path) for _, path in PATHS for c in path)

# The units of the drawing are about one point of the page.
W, GAP, LINE, TOP, INDENT = 115.0, 18.0, 13.0, 40.0, 7.0
ROWS = max(sum(len(ch) for ch in chs) for *_, chs in PARTS.values())
H = TOP + LINE * ROWS + 4.0
COL0, DX, ROW = 100.0, 21.0, 13.0                 # the grid of the paths
Y0 = 18.0 + 20.0 + ROW * len(PATHS)               # the bottom of the boxes
X = {p: i * (W + GAP) for i, p in enumerate(ORDER)}
LIFT = 10.0                                       # the height of the arrow from Part I to Part III over the boxes

ALT = ("Three rounded boxes side by side, with the numbers and titles of the chapters of each part. Part I Energy is "
       "on the left with Chapters 1 to 5, Part II Momentum is in the middle with Chapters 6 to 8, and Part III "
       "Rotation is on the right with Chapters 9 to 13. Arrows go from Part I to Part II and from Part II to Part "
       "III, and a third arrow goes over the top of the boxes from Part I to Part III. Below the boxes is a grid "
       "with five reading paths in rows and the thirteen chapters in columns, with a dot for each chapter on a path.")


@figure("s15-00-chapter-graph", size=(FULL, 3.5), alt=ALT)
def chapter_graph(c):
    y1 = Y0 + H
    for p, (part, name, chapters) in PARTS.items():
        x0, x1 = X[p], X[p] + W
        c.rounded_rect(x0, Y0, x1, y1, 6.0, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 8, y1 - 12), part, pos="right", color="accent")
        c.text((x0 + 8, y1 - 12 - LINE), name, pos="right", color="accent")
        row = 0
        for lines in chapters:
            for j, words in enumerate(lines):
                c.text((x0 + 8 + (INDENT if j else 0.0), y1 - TOP - LINE * row), words, pos="right")
                row += 1
    for a, b in ARROWS:
        if X[b] - X[a] < 2 * W:                       # neighbours: a short arrow across the gap
            c.arrow((X[a] + W + 2, Y0 + H / 2), (X[b] - 2, Y0 + H / 2), width=0.6)
        else:                                         # Part I to Part III: over the top of Part II
            xa, xb = X[a] + W / 2, X[b] + W / 2
            c.polyline([(xa, y1 + 2), (xa, y1 + LIFT), (xb, y1 + LIFT)], width=0.6)
            c.arrow((xb, y1 + LIFT), (xb, y1 + 2), width=0.6)
    # the reading paths: one row for each path, one column for each chapter
    top = Y0 - 18
    c.text((COL0 + 6 * DX, top + 2), "Chapter", color="accent")
    for k in range(1, 14):
        x = COL0 + (k - 1) * DX
        c.text((x, top - 12), str(k))
        if k % 2 == 0:
            c.region([(x - DX / 2, top - 20), (x + DX / 2, top - 20), (x + DX / 2, top - 20 - ROW * len(PATHS)),
                      (x - DX / 2, top - 20 - ROW * len(PATHS))], color="muted", k=0.93)
    for i, (name, path) in enumerate(PATHS):
        y = top - 20 - ROW * (i + 0.5)
        c.text((COL0 - 16, y), name, pos="left")
        c.segment((COL0 - 10, y), (COL0 + 12 * DX + 10, y), color="light", width=0.3)
        for k in path:
            c.point((COL0 + (k - 1) * DX, y), color="accent", r=2.4)
