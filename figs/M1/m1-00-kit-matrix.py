"""M1, front matter, fig:m1-kit-matrix. Which home lab uses which item of the kit.

The rows are the items, the columns the chapters 1 to 13. The uses come from the table of labs in
docs/plan/volumes/M1.md, section 6, with the tape measure added where a lab measures a length or a height. The
program checks that every chapter uses the phone and that every item has a use.
"""

from phb.figlib import FULL, figure, tint

KIT = [  # item, chapters
    ("a phone with phyphox", list(range(1, 14))),
    ("a second phone, to film", [12, 13]),
    ("a tape measure", [1, 2, 10, 11, 12]),
    ("string", [3, 11, 12]),
    ("small weights: a spool, nuts", [3, 12]),
    ("a toy cart, two toy cars", [3, 5]),
    ("a board for a ramp", [2, 4, 8]),
    ("marbles and balls", [2, 7, 8, 13]),
    ("a salad spinner", [2]),
    ("paper coffee filters", [4]),
    ("modelling clay", [5]),
    ("a kitchen scale", [6]),
    ("rubber bands", [6]),
    ("plastic bottles", [6, 9]),
    ("tins and a ring", [8]),
    ("a swivel chair", [9]),
    ("a box", [10]),
    ("a turntable", [13]),
]
assert all(1 in KIT[0][1] and ch in KIT[0][1] for ch in range(1, 14))
assert all(chs for _, chs in KIT)

ALT = ("A table of dots. The rows are eighteen items of the kit, from a phone with phyphox to a turntable; the "
       "columns are the thirteen chapters. The phone row has a dot in every column. Most other items have one, "
       "two or three dots.")

DX, DY = 0.62, 0.5


@figure("m1-00-kit-matrix", size=(FULL, 3.5), alt=ALT)
def matrix(c):
    top = 0.0
    for ch in range(1, 14):
        c.text((ch * DX, top + 0.05), str(ch), pos="above", size="small")
    c.text((7 * DX, top + 0.55), "chapter", pos="above", size="small", color="muted")
    for i, (item, chs) in enumerate(KIT):
        y = top - (i + 0.6) * DY
        if i % 2 == 0:
            c.polygon([(-9.3, y - DY / 2), (13.5 * DX, y - DY / 2), (13.5 * DX, y + DY / 2), (-9.3, y + DY / 2)],
                      fill=tint("accent", 0.93), color=None)
        c.text((0.2, y), item, pos="left")
        for ch in range(1, 14):
            if ch in chs:
                c.point((ch * DX, y), color="accent", r=2.3)
            else:
                c.point((ch * DX, y), color="light", r=0.9)
    c.view(-9.4, 13.7 * DX, top - (len(KIT) + 0.3) * DY, top + 1.1)
