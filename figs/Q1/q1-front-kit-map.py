"""Q1, front matter, fig:q1-kit-map. The items of the kit of Q1 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/Q1.md, section 3.1), with the price of each item
in US dollars of 2026. The program checks that Chapter 2 is the only chapter with no item (its lab is a data lab), and
that the kit costs 81 US dollars besides the phone, or 51 without the optional Geiger counter kit, as the front matter
says.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone, phyphox, spectrum app", [1, 3, 4, 8, 10, 12, 13], 0),
    ("DVD piece, card, box, tape", [1, 4, 5, 8, 13], 1),
    ("Digital multimeter", [3, 4], 15),
    ("Board, breadboard, resistors", [4], 10),
    ("Six LEDs, red to violet", [4, 9], 3),
    ("Torch bulb, two AA cells", [3], 3),
    ("Laser pointer, class 2", [5, 11, 12], 5),
    ("Razor blades, strainer, hair", [11, 12], 2),
    ("Geiger kit (optional), KCl salt", [7], 30),
    ("Magnets, scale, ruler", [10], 10),
    ("Glow-in-the-dark sticker", [9], 1),
    ("Marbles, board, card shapes", [6], 0),
    ("Carrots, grater, oil, glass", [13], 1),
]
USED = {n for _, chs, _ in KIT for n in chs}
assert set(range(1, 14)) - USED == {2}
assert sum(usd for *_, usd in KIT) == 81
assert sum(usd for item, _, usd in KIT if not item.startswith("Geiger")) == 51

X0, DX, DY = 6.2, 0.62, 0.42
ALT = ("A grid with the thirteen items of the kit in rows and the thirteen chapters in columns. A dot marks each "
       "chapter that uses an item. The phone is used in Chapters 1, 3, 4, 8, 10, 12 and 13. The piece of a DVD is "
       "used in Chapters 1, 4, 5, 8 and 13. The column of Chapter 2 has no dot.")


@figure("q1-front-kit-map", size=(FULL, 3.0), alt=ALT)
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
    for i, (item, chs, _) in enumerate(KIT):
        y = top - (i + 1) * DY
        c.text((X0 - 0.5, y), item, pos="left")
        c.segment((X0 - 0.3, y), (X0 + 12 * DX + 0.3, y), color="light", width=0.3)
        for k in chs:
            c.point((X0 + (k - 1) * DX, y), color="accent", r=2.4)
