"""T1, front matter, fig:t1-kit-map. The items of the kit of T1 and the chapters that use each one.

The table KIT follows the labs of the written chapters (content/T1-thermal-physics, the lab section of each chapter).
Chapter 13 has a data lab, so it uses no item. The program checks that every other chapter uses at least one.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Arduino or ESP32 board", [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]),
    ("DS18B20 probes (two)", [1, 2, 3, 4, 5, 6, 7, 8, 11, 12]),
    ("BMP280 pressure sensor", [1, 2, 12]),
    ("Kettle", [1, 4, 5, 6, 7, 8, 9, 12]),
    ("Kitchen scale", [4, 5, 7, 8, 9]),
    ("Vacuum flask", [4, 8]),
    ("Plug-in energy meter", [4, 9]),
    ("Ice", [1, 6, 8]),
    ("Glass jar", [1, 12]),
    ("Syringe, tube, small bottle", [2, 12]),
    ("Cardboard tube, steel shot", [3]),
    ("Infrared thermometer", [5]),
    ("Toy Stirling engine", [6]),
    ("Peltier module, heat sink", [7]),
    ("Multimeter", [7, 10]),
    ("AA cell, power resistor", [10]),
    ("Rubber bands, hair dryer", [11]),
    ("Tray, beads, two strips", [14]),
    ("Phone that films", [6, 14]),
]
CHAPTERS = 14
DATA_LAB = {13}
USED = {n for _, chs in KIT for n in chs}
assert USED == set(range(1, CHAPTERS + 1)) - DATA_LAB
assert len(KIT) == 19
use = dict(KIT)
assert use["DS18B20 probes (two)"] == [*range(1, 9), 11, 12]
assert set(use["Arduino or ESP32 board"]) == set(use["DS18B20 probes (two)"]) | {10}
assert use["Kettle"] == [1, *range(4, 10), 12]

X0, DX, DY = 6.2, 0.58, 0.38
ALT = ("A grid with the nineteen items of the kit in rows and the fourteen chapters in columns. A dot marks each "
       "chapter that uses an item. The Arduino or ESP32 board and the temperature probes are used in Chapters 1 to 8, "
       "11 and 12, and the board also in Chapter 10. The kettle is used in Chapters 1, 4 to 9 and 12. Chapter 13 has "
       "a data lab and uses no item.")


@figure("t1-front-kit-map", size=(FULL, 3.6), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + (CHAPTERS - 1) / 2 * DX, top + 0.75), "Chapter", color="accent")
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
