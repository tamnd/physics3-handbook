"""F1, front matter, fig:f1-kit-map. The items of the kit of F1 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/F1.md, section 3.3), with the ruler and the
calculator in two rows. The program checks that every chapter uses at least one item, and that the data labs of
Chapters 3, 8 and 12 need only the calculator or spreadsheet.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Calculator or spreadsheet", list(range(1, 13))),
    ("Ruler, tape measure, squared paper", [2, 4, 5, 6, 7, 9, 10, 11]),
    ("Phone with phyphox", [4, 5, 6, 7, 10]),
    ("Kitchen scale", [1, 9, 11]),
    ("Water meter, or bucket and jug", [1]),
    ("Card, aluminium foil, pin", [2]),
    ("Thread, heavy nut, tape", [4]),
    ("Plastic bottles, holes in caps", [5]),
    ("Paper cupcake cases", [6]),
    ("30 cm ruler, heavy book", [7]),
    ("Printer paper, set squares", [9]),
    ("Paper towels, food colouring", [10]),
    ("Syringe, cup, washing-up liquid", [11]),
]
CHAPTERS = 12
DATA_LABS = {3, 8, 12}
USED = {n for _, chs in KIT for n in chs}
assert USED == set(range(1, CHAPTERS + 1))
assert all(not (DATA_LABS & set(chs)) for _, chs in KIT[1:])     # a data lab needs no other item
assert sum(len(chs) == 1 for _, chs in KIT) == 9                    # the ALT says nine items are used in one chapter

X0, DX, DY = 7.6, 0.7, 0.42
ALT = ("A grid with the thirteen items of the kit in rows and the twelve chapters in columns. A dot marks each chapter "
       "that uses an item. The calculator or spreadsheet is used in every chapter. The ruler, tape measure and squared "
       "paper are used in Chapters 2, 4, 5, 6, 7, 9, 10 and 11. The phone with phyphox is used in Chapters 4, 5, 6, 7 "
       "and 10, and the kitchen scale in Chapters 1, 9 and 11. Each of the other nine items is used in one chapter.")


@figure("f1-front-kit-map", size=(FULL, 3.2), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + 5.5 * DX, top + 0.75), "Chapter", color="accent")
    for k in range(1, CHAPTERS + 1):
        x = X0 + (k - 1) * DX
        c.text((x, top + 0.3), str(k))
        if k % 2 == 0:
            c.region([(x - DX / 2, -DY / 2), (x + DX / 2, -DY / 2), (x + DX / 2, top - DY / 2),
                      (x - DX / 2, top - DY / 2)], color="muted", k=0.93)
    for i, (item, chs) in enumerate(KIT):
        y = top - (i + 1) * DY
        c.text((X0 - 0.5, y), item, pos="left")
        c.segment((X0 - 0.3, y), (X0 + (CHAPTERS - 1) * DX + 0.3, y), color="light", width=0.3)
        for k in chs:
            c.point((X0 + (k - 1) * DX, y), color="accent", r=2.4)
