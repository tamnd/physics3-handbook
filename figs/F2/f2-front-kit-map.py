"""F2, front matter, fig:f2-kit-map. The items of the kit of F2 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/F2.md, section 3.4). The program checks that every
chapter uses at least one item and that the phone is used in every chapter.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone with phyphox", list(range(1, 14))),
    ("Laptop: spreadsheet or Python", list(range(3, 14))),
    ("Tape measure, ruler, squared paper", [2, 3, 5, 6, 9]),
    ("Thread, zip bag, tape, hook", [3, 5, 9, 12, 13]),
    ("Digital caliper", [2, 7]),
    ("Kitchen scale and coins", [1, 7]),
    ("Steel ball or marble", [8, 12]),
    ("Wine glass or small bell", [10]),
    ("Geiger counter kit (optional)", [4]),
]
CHAPTERS = 13
USED = {n for _, chs in KIT for n in chs}
assert USED == set(range(1, CHAPTERS + 1))
assert KIT[0][1] == list(range(1, CHAPTERS + 1))

X0, DX, DY = 7.0, 0.62, 0.42
ALT = ("A grid with the nine items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter "
       "that uses an item. The phone with phyphox is used in every chapter, and the laptop in Chapters 3 to 13. The "
       "tape measure and ruler are used in Chapters 2, 3, 5, 6 and 9, the thread and hook in Chapters 3, 5, 9, 12 and "
       "13, the caliper in Chapters 2 and 7, the kitchen scale and coins in Chapters 1 and 7, the steel ball in "
       "Chapters 8 and 12, the wine glass in Chapter 10, and the optional Geiger counter in Chapter 4.")


@figure("f2-front-kit-map", size=(FULL, 2.5), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + 6 * DX, top + 0.75), "Chapter", color="accent")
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
