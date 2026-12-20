"""F3, front matter, fig:f3-kit-map. The items of the kit of F3 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/F3.md, section 3.3). The program checks that
every chapter uses at least one item, and that the phone is used in every chapter whose lab reads a phone sensor.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone with phyphox", [1, 2, 5, 7, 8, 9, 11, 14]),
    ("Phone camera, video", [2, 11]),
    ("Protractor, rulers, squared paper", [1, 2, 4, 6, 8]),
    ("Thread, a nut, tape", [2, 4]),
    ("Cardboard, pin, plumb line", [4]),
    ("Kitchen scale, rubber bands, bottles", [3, 11]),
    ("Magnet, cardboard box", [6, 8]),
    ("Multimeter, resistors, breadboard", [10, 13]),
    ("9 V battery", [10]),
    ("Arduino board, capacitor, coil", [13]),
    ("Kitchen thermometer, mug", [12]),
    ("Rulers, plasticine, heavy book", [11]),
    ("Second phone or laptop", [14]),
]
CHAPTERS = 14
USED = {n for _, chs in KIT for n in chs}
assert USED == set(range(1, CHAPTERS + 1))
SENSOR = {1, 2, 5, 6, 7, 8, 9, 14}  # the chapters whose lab reads a phone sensor (6: the magnetometer)
assert SENSOR - {6} <= set(KIT[0][1])

X0, DX, DY = 7.0, 0.62, 0.42
ALT = ("A grid with the thirteen items of the kit in rows and the fourteen chapters in columns. A dot marks each "
       "chapter that uses an item. The phone with phyphox is used in Chapters 1, 2, 5, 7, 8, 9, 11 and 14. The "
       "multimeter is used in Chapters 10 and 13, and the Arduino board in Chapter 13. Every chapter uses at least "
       "one item.")


@figure("f3-front-kit-map", size=(FULL, 3.2), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + 6.5 * DX, top + 0.75), "Chapter", color="accent")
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
