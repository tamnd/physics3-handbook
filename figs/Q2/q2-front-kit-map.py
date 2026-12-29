"""Q2, front matter, fig:q2-kit-map. The items of the kit of Q2 and the chapters that use each one.

KIT was read out of the kit lists of the fourteen labs, with prices in US dollars of 2026. The program checks that the
kit costs 57 dollars besides the phone, as the front matter says, and that every chapter uses at least one item.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone, phyphox, light meter app", [1, 2, 3, 4, 5, 13], 0),
    ("Card, tape, rulers, protractor", [1, 2, 3, 4, 5, 9, 13], 2),
    ("Laser pointer, class 2", [1], 5),
    ("Slide, black paint, two blades", [1], 6),
    ("Pipe, washers, clay, earphone", [2], 8),
    ("Glass prism, lens, magnifier", [3], 25),
    ("Sheet of polarizing film", [5], 8),
    ("LED lamp, clear plastic", [5], 0),
    ("Cord, thread, bands, nuts", [4, 13], 3),
    ("Three bottles, broomstick", [4], 0),
    ("Belt, heavy books", [1, 3, 5, 9, 13], 0),
    ("Calculator, squared paper", [4, 6, 7, 8, 10, 11, 12], 0),
]
assert len(KIT) == 12
assert {n for _, chapters, _ in KIT for n in chapters} == set(range(1, 14))
assert sum(usd for *_, usd in KIT) == 57

X0, DX, DY = 6.2, 0.62, 0.44
ALT = ("A grid with twelve items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter that "
       "uses an item. The phone has dots in Chapters 1 to 5 and 13. Card, tape and rulers have dots in Chapters 1 to 5, "
       "9 and 13. The calculator with squared paper has dots in Chapters 4, 6, 7, 8, 10, 11 and 12. Each other item has "
       "one to five dots.")


@figure("q2-front-kit-map", size=(FULL, 2.9), alt=ALT)
def kit_map(c):
    top = len(KIT) * DY
    c.text((X0 + 6 * DX, top + 0.75), "Chapter", color="accent")
    for k in range(1, 14):
        x = X0 + (k - 1) * DX
        c.text((x, top + 0.3), str(k))
        if k % 2 == 0:
            c.region([(x - DX / 2, -DY / 2), (x + DX / 2, -DY / 2), (x + DX / 2, top - DY / 2),
                      (x - DX / 2, top - DY / 2)], color="muted", k=0.93)
    for i, (item, chapters, _) in enumerate(KIT):
        y = top - (i + 1) * DY
        c.text((X0 - 0.5, y), item, pos="left")
        c.segment((X0 - 0.3, y), (X0 + 12 * DX + 0.3, y), color="light", width=0.3)
        for k in chapters:
            c.point((X0 + (k - 1) * DX, y), color="accent", r=2.4)
