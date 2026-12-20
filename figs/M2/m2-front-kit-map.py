"""M2, front matter, fig:m2-kit-map. The items of the kit of M2 and the chapters that use each one.

The table KIT follows the home labs of the written chapters, and the plan of the volume (docs/plan/volumes/M2.md,
section 3.2) for Chapters 7 and 9, whose labs are not written yet. The program checks that every chapter uses at least
one item, and that the phone is used in every chapter that has a sound lab.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone with phyphox", [1, 3, 8, 9, 10, 11, 12]),
    ("Second phone", [3, 11, 12]),
    ("Phone camera, Tracker", [2, 4, 5, 6, 7, 10]),
    ("Spring, rubber bands, bags", [1]),
    ("Kitchen scale", [1, 2, 4, 5, 6, 7, 8]),
    ("Luggage scale", [6]),
    ("Bottles, thread, bucket", [2, 4, 6, 8]),
    ("Strong cord, chairs, broom", [4, 5, 6, 11]),
    ("Wine glass, clear shield", [3]),
    ("Elastic cord, nuts", [5, 7]),
    ("Slinkies, rope", [6, 7, 12]),
    ("Small powered speakers", [8, 10, 12]),
    ("Clear tube, nylon line", [8]),
    ("Baking dish, straw, lamp", [10]),
    ("Guitar or string, whistle", [9]),
    ("Padded pouch, thermometer", [11]),
    ("Tape measure", [1, 2, 4, 5, 6, 7, 8, 11, 12]),
]
CHAPTERS = 12
USED = {n for _, chs in KIT for n in chs}
assert USED == set(range(1, CHAPTERS + 1))
SOUND = {3, 8, 9, 11, 12}          # the chapters whose lab records sound
assert SOUND <= set(KIT[0][1])

X0, DX, DY = 6.2, 0.62, 0.38
ALT = ("A grid with the seventeen items of the kit in rows and the twelve chapters in columns. A dot marks each "
       "chapter that uses an item. The phone with phyphox is used in Chapters 1, 3, 8, 9, 10, 11 and 12. Tracker and "
       "the phone camera are used in Chapters 2, 4, 5, 6, 7 and 10. Every chapter uses at least one item.")


@figure("m2-front-kit-map", size=(FULL, 3.6), alt=ALT)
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
