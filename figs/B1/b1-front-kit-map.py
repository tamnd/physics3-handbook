"""B1, front matter, fig:b1-kit-map. The items of the kit of B1 and the chapters that use each one.

The table KIT is the kit of the plan of the volume (docs/plan/volumes/B1.md, section 3.1), with the price in US dollars
of 2026 (0 for a thing that the reader has at home). The program checks that every chapter uses the phone, and that the
kit costs about 90 US dollars besides the phone, the kitchen and the bicycle, as the front matter says.
"""

from phb.figlib import FULL, figure

KIT = [
    ("Phone, phyphox, video tracker", list(range(1, 13)), 0),
    ("Phone clamp, small tripod", [1, 3, 5, 8, 10], 10),
    ("Tape measure, rule, string, tape", [1, 2, 3, 5, 9, 12], 5),
    ("Six sports balls", [1, 3], 15),
    ("Kitchen scales", [1, 6, 7, 9, 12], 20),
    ("Probe thermometer", [6, 7], 10),
    ("Kettle, pot, microwave oven, eggs", [6, 7], 0),
    ("Ice, salt, glass jar", [7], 0),
    ("Glass plates, straws, tea leaves", [8], 3),
    ("Guitar string on a plank", [9], 8),
    ("Round flask, hose, milk, polariser", [10], 5),
    ("ESP32 board, BME280 sensor, bottle", [11], 12),
    ("Raw eggs, bags, card, straws", [12], 2),
    ("A bicycle", [5], 0),
]
assert all(n in KIT[0][1] for n in range(1, 13))
assert sum(usd for *_, usd in KIT) == 90

X0, DX, DY = 7.4, 0.62, 0.42
ALT = ("A grid with the fourteen items of the kit in rows and the twelve chapters in columns. A dot marks each "
       "chapter that uses an item. The phone is used in all twelve chapters. The tape measure is used in Chapters 1, "
       "2, 3, 5, 9 and 12, the tripod in Chapters 1, 3, 5, 8 and 10. Each of the last eight items is used in one or "
       "two chapters.")


@figure("b1-front-kit-map", size=(FULL, 3.3), alt=ALT)
def kit_map(c):
    n = len(KIT)
    top = n * DY
    c.text((X0 + 5.5 * DX, top + 0.75), "Chapter", color="accent")
    for k in range(1, 13):
        x = X0 + (k - 1) * DX
        c.text((x, top + 0.3), str(k))
        if k % 2 == 0:
            c.region([(x - DX / 2, -DY / 2), (x + DX / 2, -DY / 2), (x + DX / 2, top - DY / 2),
                      (x - DX / 2, top - DY / 2)], color="muted", k=0.93)
    for i, (item, chs, _) in enumerate(KIT):
        y = top - (i + 1) * DY
        c.text((X0 - 0.5, y), item, pos="left")
        c.segment((X0 - 0.3, y), (X0 + 11 * DX + 0.3, y), color="light", width=0.3)
        for k in chs:
            c.point((X0 + (k - 1) * DX, y), color="accent", r=2.4)
