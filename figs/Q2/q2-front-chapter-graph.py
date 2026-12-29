"""Q2, front matter, fig:q2-chapter-graph. The thirteen chapters of Q2, their parts, and the arrows between them.

USES lists the chapters whose equations, figures or sections each chapter uses. It was read out of the references of
the finished text; a passing mention in an example is left out (Chapter 5 mentions 4, Chapter 9 mentions 8). An arrow
is drawn from a chapter to another when the second one uses the first and no longer way through a third chapter exists.
The program checks the drawn arrows. It also checks that each reading path of the front matter is closed.
"""

from phb.figlib import FULL, figure, tint

USES = {1: [], 2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2, 4, 5], 7: [1, 2, 4, 5, 6], 8: [1, 2, 4, 6, 7],
        9: [1, 5, 7], 10: [1, 2, 5, 6, 7, 8, 9], 11: [2, 4, 5, 6, 7, 8, 9], 12: [2, 3, 4, 6, 8, 10, 11],
        13: [4, 5, 6, 7, 8, 9, 11]}
assert all(u < c for c, us in USES.items() for u in us)


def above(c):
    """All chapters that c needs, directly or through others."""
    out = set(USES[c])
    for u in USES[c]:
        out |= above(u)
    return out


ARROWS = [(u, c) for c in USES for u in sorted(above(c)) if not any(u in above(v) for v in above(c))]
assert sorted(ARROWS) == [(1, 2), (2, 3), (2, 4), (2, 5), (3, 12), (4, 6), (5, 6), (6, 7), (7, 8), (7, 9), (8, 10),
                          (8, 11), (9, 10), (9, 11), (10, 12), (11, 12), (11, 13)]
# The reading paths of the front matter. The last two go on with the first four sections of Chapter 13 or 12.
PATHS = {"one term": [1, 2, 4, 5, 6, 7, 8], "two states": [1, 2, 4, 5, 6, 7, 9],
         "chemistry": [1, 2, 4, 5, 6, 7, 8, 9, 10, 11]}
assert all(set(USES[c]) <= set(path) for path in PATHS.values() for c in path)

NAMES = {1: "1 The wave function", 2: "2 Stationary states", 3: "3 Tunnelling", 4: "4 The oscillator",
         5: "5 The formalism", 6: "6 Uncertainty", 7: "7 Angular momentum", 8: "8 The hydrogen atom",
         9: "9 Spin one half", 10: "10 Identical particles", 11: "11 Perturbation theory", 12: "12 Variation and WKB",
         13: "13 Transitions"}
PARTS = [("I Waves", [1, 2, 3, 4], tint("accent", 0.85)), ("II States", [5, 6], "white"),
         ("III Atoms", [7, 8, 9, 10], tint("ink", 0.88)), ("IV Approximations", [11, 12, 13], tint("accent", 0.6))]
FILL = {n: fill for _, chapters, fill in PARTS for n in chapters}
assert sorted(FILL) == list(range(1, 14))

W, H, ROW = 5.7, 1.05, 1.68
LEFT, C1, C2 = 2.85, 9.9, 16.95
MID = (C1 + C2) / 2
PLACE = {1: (C1, 0), 2: (C1, 1), 3: (LEFT, 2), 4: (C1, 2), 5: (C2, 2), 6: (MID, 3), 7: (MID, 4), 8: (C1, 5), 9: (C2, 5),
         10: (C1, 6), 11: (C2, 6), 12: (C1, 7), 13: (C2, 7)}

ALT = ("Thirteen boxes, one for each chapter, in eight rows from top to bottom. The colour of a box tells its part. "
       "Arrows go from Chapter 1 to 2, from 2 to 3, 4 and 5, from 4 and 5 to 6, from 6 to 7, from 7 to 8 and 9, from 8 "
       "and 9 to 10 and 11, from 3, 10 and 11 to 12, and from 11 to 13.")


def spot(n):
    x, row = PLACE[n]
    return x, -row * ROW


@figure("q2-front-chapter-graph", size=(FULL, 3.5), alt=ALT)
def chapter_graph(c):
    for a, b in ARROWS:
        (xa, ya), (xb, yb) = spot(a), spot(b)
        if (a, b) == (3, 12):   # down the left side, past the other chapters
            c.path([(xa, ya - H / 2), (xa, yb), (xb - W / 2 - 0.06, yb)], arrow="->", width=0.6)
            continue
        # a slanted arrow starts and ends a little off the middle of the box
        step = 0.22 * (xb - xa)
        step = max(-1.4, min(1.4, step))
        c.arrow((xa + step, ya - H / 2), (xb - step, yb + H / 2 + 0.06), width=0.6)
    for n, name in NAMES.items():
        x, y = spot(n)
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.15, color="ink", width=0.6, fill=FILL[n])
        c.text((x, y), name)
    for i, (part, _, fill) in enumerate(PARTS):
        y = 0.3 - 0.72 * i
        c.rounded_rect(C1 + W / 2 + 0.9, y - 0.22, C1 + W / 2 + 1.7, y + 0.22, 0.08, color="ink", width=0.5, fill=fill)
        c.text((C1 + W / 2 + 1.95, y), part, pos="right")
