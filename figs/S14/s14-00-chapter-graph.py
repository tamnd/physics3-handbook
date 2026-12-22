"""S14, front matter, fig:s14-chapter-graph. The two parts of S14 with their chapters, and the three reading paths.

The arrow from Part I to Part II says that a chapter of Part II uses a chapter of Part I. The program checks the arrow
against the chapters that each chapter uses (below): every use goes from an earlier chapter to a later one, and no
chapter of Part I uses a chapter of Part II. It also checks that each reading path of the front matter is closed: a
chapter on a path uses only chapters on the same path. A chapter that recalls one result of another chapter in a
paragraph does not use that chapter: Chapter 9 recalls free fall from Chapter 4, and Chapter 10 recalls the sum of two
perpendicular vectors from Chapter 5.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Describing motion", ["1 Measuring motion", "2 Velocity", "3 Acceleration", "4 Free fall",
                                          "5 Motion in two dimensions"]),
    "II": ("Part II", "Newton's laws", ["6 The first law", "7 The second law", "8 Third law, free-body diagrams",
                                        "9 Weight and apparent weight", "10 Friction and slopes", "11 Drag",
                                        "12 Springs, ropes and materials", "13 Newton's laws at work"]),
}
PART_OF = {int(ch.split()[0]): p for p, (_, _, chs) in PARTS.items() for ch in chs}
assert sorted(PART_OF) == list(range(1, 14))
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/S14.md, section 4).
USES = {2: [1], 3: [1, 2], 4: [3], 5: [2, 4], 6: [2, 3], 7: [3, 6], 8: [6, 7], 9: [7, 8], 10: [7, 8, 9],
        11: [4, 7, 9], 12: [7, 8], 13: [3, 5, 7, 8, 9, 10, 12]}
assert all(u < c for c, us in USES.items() for u in us)            # no cycle: every use goes forward
assert not any(PART_OF[u] == "II" and PART_OF[c] == "I" for c, us in USES.items() for u in us)
assert any(PART_OF[u] == "I" and PART_OF[c] == "II" for c, us in USES.items() for u in us)
# The reading paths of the front matter
PATHS = [("Motion", [1, 2, 3, 4, 5]), ("Forces", [1, 2, 3, 6, 7, 8, 9, 10]), ("Full path", list(range(1, 14)))]
assert all(set(USES.get(c, [])) <= set(path) for _, path in PATHS for c in path)

# The units of the drawing are about one point of the page.
W, GAP, LINE, TOP = 180.0, 21.0, 13.0, 44.0
Y0 = 78.0                                         # the bottom of the boxes
H = TOP + LINE * max(len(chs) for *_, chs in PARTS.values()) + 4.0
X = {"I": 0.0, "II": W + GAP}
COL0, DX, ROW = 100.0, 21.0, 15.0                 # the grid of the paths

ALT = ("Two rounded boxes side by side, with the numbers and titles of the chapters of each part. Part I Describing "
       "motion is on the left with Chapters 1 to 5, and Part II Newton's laws is on the right with Chapters 6 to 13. "
       "An arrow goes from Part I to Part II. Below the boxes is a grid with three reading paths in rows and the "
       "thirteen chapters in columns, with a dot for each chapter on a path.")


@figure("s14-00-chapter-graph", size=(FULL, 3.3), alt=ALT)
def chapter_graph(c):
    for p, (part, name, chapters) in PARTS.items():
        x0, x1, y1 = X[p], X[p] + W, Y0 + H
        c.rounded_rect(x0, Y0, x1, y1, 6.0, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 8, y1 - 12), part, pos="right", color="accent")
        c.text((x0 + 8, y1 - 12 - LINE), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 8, y1 - TOP - LINE * i), ch, pos="right")
    c.arrow((W + 2, Y0 + H / 2), (W + GAP - 2, Y0 + H / 2), width=0.6)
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
