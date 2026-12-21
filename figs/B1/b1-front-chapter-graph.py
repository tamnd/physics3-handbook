"""B1, front matter, fig:b1-chapter-graph. The three parts of B1, the chapters in each, M1 above them and the volumes
to read next below them.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program
checks the arrows against the list of chapter prerequisites below: there is an arrow from part P to part Q exactly when
a chapter of Q uses a chapter of P. It also checks that each reading path of the front matter is closed: a chapter on a
path uses only chapters on the same path.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Sport and the body", ["1 Kicks and throws", "2 Running and jumping", "3 Bounces and collisions",
                                           "4 The body as an engine", "5 Bicycles and balance"]),
    "II": ("Part II", "The kitchen", ["6 Cooking", "7 Boiling and freezing", "8 Water at small scales"]),
    "III": ("Part III", "Sound, light, weather, safety", ["9 Music", "10 Colour and light", "11 Weather at home",
                                                          "12 Safety"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the plan of the volume (docs/plan/volumes/B1.md, section 4): the spin of a
# ball (Chapter 1) in the bounce of Chapter 3, the heat flow of Chapter 6 in the boiling of Chapter 7, and the
# saturation vapour pressure of Chapter 7 in the humidity of Chapter 11. Each other chapter needs only M1.
USES = {3: [1], 7: [6], 11: [7]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == [("II", "III")]
PATHS = {"sport": [1, 2, 3, 4, 5], "kitchen": [6, 7, 8], "sound, light and weather": [6, 7, 9, 10, 11],
         "one term": [1, 3, 6, 7, 10, 12]}
assert all(set(USES.get(c, [])) <= set(path) for path in PATHS.values() for c in path)

ORDER = ["I", "II", "III"]
WID = {"I": 5.3, "II": 5.2, "III": 6.5}
GAP, LINE, TOP = 0.6, 0.55, 1.35
X = {}
x = 0.0
for p in ORDER:
    X[p] = x
    x += WID[p] + GAP
RIGHT = x - GAP
H = TOP + LINE * max(len(PARTS[p][2]) for p in PARTS) + 0.2
BAR = 0.75                      # the height of the bars of M1 and of the next volumes
UP, DOWN = H + 0.7, -0.7        # the lower edge of the bar of M1, the upper edge of the bar below

ALT = ("Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters: "
       "Part I Sport and the body, Part II The kitchen, Part III Sound, light, weather, safety. A bar above the boxes "
       "says M1 Mechanics, and an arrow goes from it down to each box. One arrow goes from Part II to Part III. A bar "
       "below the boxes names the volumes to read next: M2 Oscillations and Waves, T1 Thermal Physics and B2 Energy "
       "and Environmental Physics, with arrows from the three boxes down to it.")


@figure("b1-front-chapter-graph", size=(FULL, 2.9), alt=ALT)
def chapter_graph(c):
    c.rounded_rect(0, UP, RIGHT, UP + BAR, 0.12, color="ink", width=0.6, fill=tint("muted", 0.9))
    c.text((RIGHT / 2, UP + BAR / 2), "M1 Mechanics: used by every chapter")
    c.rounded_rect(0, DOWN - BAR, RIGHT, DOWN, 0.12, color="ink", width=0.6, fill=tint("muted", 0.9))
    c.text((RIGHT / 2, DOWN - BAR / 2), "Next: M2 Oscillations and Waves, T1 Thermal Physics, B2 Energy")
    gap = 0.08
    for p, (part, name, chapters) in PARTS.items():
        x0, x1 = X[p], X[p] + WID[p]
        c.rounded_rect(x0, 0, x1, H, 0.15, color="accent", width=0.6, fill=tint("accent", 0.9))
        c.text((x0 + 0.2, H - 0.3), part, pos="right", color="accent")
        c.text((x0 + 0.2, H - 0.3 - LINE), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, H - TOP - LINE * i - 0.15), ch, pos="right")
        xm = (x0 + x1) / 2
        c.arrow((xm, UP - gap), (xm, H + gap), width=0.6)
        c.arrow((xm, -gap), (xm, DOWN + gap), width=0.6)
    for a, b in ARROWS:
        y = 0.8                 # below the last chapter of Part II
        c.arrow((X[a] + WID[a] + gap, y), (X[b] - gap, y), width=0.8, color="accent")
