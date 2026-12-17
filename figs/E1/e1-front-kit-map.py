"""E1, front matter, fig:e1-kit-map. The items of the kit of E1 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/E1.md, section 3.1), with the phone also in
Chapter 1, where the balloon lab measures the angle on a photo. The program checks that every chapter but 12 uses at
least one item, and that Chapter 12 uses none: its lab uses the results of Chapters 5 and 8.
"""

from phb.figlib import FULL, figure, tint

KIT = [
    ("Phone with phyphox", [1, 7, 8, 9, 10, 11, 13]),
    ("Balloons, tape, can, foil", [1, 2, 3, 5]),
    ("Multimeter", [4, 5, 6, 11]),
    ("Arduino board, breadboard", [6, 11]),
    ("Resistors, capacitors", [6, 11]),
    ("Enamelled copper wire", [8, 10, 11]),
    ("Magnets, copper and Al pipes", [9, 10]),
    ("Hall sensor module", [7]),
    ("Kitchen scale, 0.01 g", [8, 9]),
    ("Batteries, power resistor", [4, 7, 8]),
    ("Pencil, paper, salt water", [4]),
    ("Microwave oven, chocolate", [13]),
]
USED = {n for _, chs in KIT for n in chs}
assert USED == set(range(1, 14)) - {12}

X0, DX, DY = 6.2, 0.62, 0.42
ALT = ("A grid with the twelve items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter "
       "that uses an item. The phone is used in Chapters 1, 7, 8, 9, 10, 11 and 13. Balloons, tape and foil are used "
       "in Chapters 1, 2, 3 and 5. Chapter 12 uses no item, because its lab uses the results of Chapters 5 and 8.")


@figure("e1-front-kit-map", size=(FULL, 3.0), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + 6 * DX, top + 0.75), "Chapter", color="accent")
    for k in range(1, 14):
        x = X0 + (k - 1) * DX
        c.text((x, top + 0.3), str(k))
        if k % 2 == 0:
            c.region([(x - DX / 2, -DY / 2), (x + DX / 2, -DY / 2), (x + DX / 2, top - DY / 2),
                      (x - DX / 2, top - DY / 2)], color="muted", k=0.93)
    for i, (item, chs) in enumerate(KIT):
        y = top - (i + 1) * DY
        c.text((X0 - 0.5, y), item, pos="left")
        c.segment((X0 - 0.3, y), (X0 + 12 * DX + 0.3, y), color="light", width=0.3)
        for k in chs:
            c.point((X0 + (k - 1) * DX, y), color="accent", r=2.4)
