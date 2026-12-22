"""S14, front matter, fig:s14-kit-map. The items of the kit of S14 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/S14.md, section 3.1), with the price of each item
in US dollars of 2026. The program checks what the front matter says: the tape measure is used in every chapter, each
chapter uses at least one other item, and the kit costs about 70 US dollars besides the phone and the computer.
"""

from phb.figlib import FULL, figure

ALL = list(range(1, 14))
KIT = [
    ("Phone with phyphox", [1, 4, 7, 9], 0),
    ("Computer with Tracker", [2, 3, 5, 6, 11, 13], 0),
    ("Second phone to film, tripod", [2, 3, 5, 6, 11, 13], 10),
    ("Tape measure, metre stick, ruler", ALL, 5),
    ("Board about 1.5 m, books", [3, 10], 0),
    ("Marble or steel ball, tennis ball", [3, 4, 5], 2),
    ("Toy car or cart, rubber band", [2, 6, 7], 5),
    ("Two luggage scales", [8], 15),
    ("Kitchen scale", [7, 12, 13], 15),
    ("Paper cupcake cases", [11], 2),
    ("Fishing line or wire, goggles", [12], 10),
    ("Two bottles, rod, string", [13], 5),
    ("Cushions or a towel", [1, 4, 7, 9], 0),
]
TAPE = 3
assert KIT[TAPE][1] == ALL
assert all(any(k in chs for i, (_, chs, _) in enumerate(KIT) if i != TAPE) for k in ALL)
assert abs(sum(usd for *_, usd in KIT) - 70) <= 2

# The units of the drawing are about one point of the page.
X0, DX, DY = 168.0, 16.5, 12.5
ALT = ("A grid with the thirteen items of the kit in rows and the thirteen chapters in columns. A dot marks each "
       "chapter that uses an item. The tape measure is used in every chapter. The phone with phyphox is used in "
       "Chapters 1, 4, 7 and 9, and the computer with Tracker in Chapters 2, 3, 5, 6, 11 and 13.")


@figure("s14-00-kit-map", size=(FULL, 2.75), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + 6 * DX, top + 22), "Chapter", color="accent")
    for k in ALL:
        x = X0 + (k - 1) * DX
        c.text((x, top + 8), str(k))
        if k % 2 == 0:
            c.region([(x - DX / 2, -DY / 2), (x + DX / 2, -DY / 2), (x + DX / 2, top - DY / 2),
                      (x - DX / 2, top - DY / 2)], color="muted", k=0.93)
    for i, (item, chs, _) in enumerate(KIT):
        y = top - (i + 1) * DY
        c.text((X0 - 12, y), item, pos="left")
        c.segment((X0 - 8, y), (X0 + 12 * DX + 8, y), color="light", width=0.3)
        for k in chs:
            c.point((X0 + (k - 1) * DX, y), color="accent", r=2.4)
