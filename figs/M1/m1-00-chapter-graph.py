"""M1, front matter, fig:m1-chapter-graph. The thirteen chapters, the chapters that each one uses, and three paths.

Each chapter uses the chapter before it, apart from Chapters 8, 11 and 13. An arc on the left joins a chapter to a
later chapter that also uses it (docs/plan/volumes/M1.md, section 3). The three columns on the right are the reading paths of the same section: a
full dot is a chapter to read, a ring a chapter to read in part or as extra reading. The program checks that every
arc goes forward and that each path contains the chapters that its chapters use.
"""

import math

from phb.figlib import FULL, figure, tint

PARTS = [("Part I  Motion and its laws", [1, 2, 3, 4]), ("Part II  Conservation laws", [5, 6, 7]),
         ("Part III  Rotation", [8, 9, 10]), ("Part IV  Gravitation and frames", [11, 12, 13])]
TITLES = {1: "Describing motion", 2: "Motion in two and three dimensions", 3: "Newton's laws",
          4: "Forces of the everyday world", 5: "Momentum", 6: "Work and energy", 7: "Collisions",
          8: "Rotation about a fixed axis", 9: "Angular momentum", 10: "Statics", 11: "Universal gravitation",
          12: "Orbits", 13: "Accelerated frames"}
# The extra uses: chapter: the earlier chapters it uses, apart from the chapter before it.
USES = {5: [3], 6: [4, 5], 7: [5, 6], 8: [2, 5, 6], 9: [8], 10: [4, 6, 8], 11: [2, 6], 12: [6, 9, 11],
        13: [2, 9, 11]}
NOT_BEFORE = {8, 11, 13}     # these chapters do not need the chapter before them
ARCS = sorted({(u, ch) for ch, us in USES.items() for u in us if u != ch - 1})
assert all(u < ch for u, ch in ARCS)
FULLDOT, RING = 2, 1
CORE = {n: FULLDOT for n in (1, 2, 3, 4, 5, 6, 8, 9, 11)}
KEPLER = {1: FULLDOT, 2: FULLDOT, 3: FULLDOT, 5: FULLDOT, 6: FULLDOT, 8: RING, 9: RING, 11: FULLDOT, 12: FULLDOT}
SEMESTER = {**{n: FULLDOT for n in range(1, 10)}, 11: FULLDOT, 10: RING, 12: RING, 13: RING}
PATHS = [("core", CORE), ("Kepler", KEPLER), ("a term", SEMESTER)]


def uses(ch):
    before = {ch - 1} if ch > 1 and ch not in NOT_BEFORE else set()
    return set(USES.get(ch, [])) | before


# Each path holds what its chapters use. The way to Kepler skips Chapter 4: the parts of Chapters 5 and 6 that use
# friction and springs can wait.
for name, path in PATHS:
    for ch in path:
        missing = uses(ch) - set(path)
        assert missing <= ({4} if name == "Kepler" else set()), (name, ch, missing)

ROW = 1.0
Y, y = {}, 0.0
HEAD = {}
for title, chs in PARTS:
    HEAD[title] = y
    y -= ROW
    for ch in chs:
        Y[ch] = y
        y -= ROW
    y -= 0.25
COLS = [12.0, 14.3, 16.6]

ALT = ("A list of the thirteen chapters in four parts, with a dot for each chapter on a vertical line. Arcs on the "
       "left join each chapter to the later chapters that use it, for example Chapter 2 to Chapters 8, 11 and 13, "
       "and Chapter 6 to Chapters 8, 10, 11 and 12. Three columns on the right mark three reading paths: the core, "
       "the shortest way to Kepler's laws, and a course of one term.")


@figure("m1-00-chapter-graph", size=(FULL, 3.6), alt=ALT)
def graph(c):
    for title, chs in PARTS:
        c.text((-0.25, HEAD[title]), title, pos="right", color="accent")
    for i, (name, _) in enumerate(PATHS):
        c.text((COLS[i], HEAD[PARTS[0][0]]), name, pos="center", size="small")
    for ch in range(1, 13):
        c.segment((0, Y[ch]), (0, Y[ch + 1]), color="muted", width=0.5)
    for u, ch in ARCS:
        a, b = Y[u], Y[ch]
        rx, mid, ry = 0.42 * (ch - u), (a + b) / 2, (a - b) / 2
        pts = [(-rx * math.sin(t), mid + ry * math.cos(t)) for t in [math.pi * k / 40 for k in range(41)]]
        c.path(pts, color="ink", width=0.45, smooth=True)
    for ch, t in TITLES.items():
        c.point((0, Y[ch]), color="accent", r=2.0)
        c.text((0.35, Y[ch]), f"{ch}  {t}", pos="right")
        for i, (_, path) in enumerate(PATHS):
            mark = path.get(ch)
            if mark == FULLDOT:
                c.point((COLS[i], Y[ch]), color="accent", r=2.4)
            elif mark == RING:
                c.point((COLS[i], Y[ch]), color="accent", r=2.4, hollow=True)
            else:
                c.point((COLS[i], Y[ch]), color="light", r=1.0)
    c.view(-5.0, 17.8, y + 0.3, 0.6)
