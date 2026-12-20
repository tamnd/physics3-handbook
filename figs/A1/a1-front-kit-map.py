"""A1, front matter, fig:a1-kit-map. The items of the kit of A1 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/A1.md, section 3.1). The program checks that the
chapters with no item are exactly the four with data labs (8, 9, 11 and 12), and that the kit costs about 65 US dollars
of 2026 besides the phone, as the front matter says.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone, phyphox, sky app", [1, 2, 3, 4, 6, 7, 10, 13], 0),
    ("Phone clamp, small tripod", [1, 3, 6, 10], 10),
    ("Binoculars", [3, 10], 40),
    ("Stick, plumb line, level, tape", [2], 5),
    ("Card, foil, pin, ruler", [2, 7], 0),
    ("DVD piece or grating", [5], 5),
    ("LED desk lamp, ball on a thread", [13], 0),
    ("Red torch", [1, 3, 4, 10], 3),
]
USED = {n for _, chs, _ in KIT for n in chs}
assert set(range(1, 14)) - USED == {8, 9, 11, 12}
assert abs(sum(usd for *_, usd in KIT) - 65) <= 5

X0, DX, DY = 6.2, 0.62, 0.42
ALT = ("A grid with the eight items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter "
       "that uses an item. The phone is used in Chapters 1, 2, 3, 4, 6, 7, 10 and 13. The binoculars are used in "
       "Chapters 3 and 10. Chapters 8, 9, 11 and 12 use no item, because their labs are data labs.")


@figure("a1-front-kit-map", size=(FULL, 2.2), alt=ALT)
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
