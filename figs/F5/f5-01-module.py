"""F5, Chapter 1, fig:gop-module. The folders of the module of the book that Chapter 1 uses.

The tree of examples/: go.mod at the top, the package F5/fall with fall.go and fall_test.go, and the command
F5/fallcsv with fallcsv.go. Arrows run from the tests to the code they test and from the command to the package it
imports.
"""

from phb.figlib import FULL, figure, style, tint

ALT = ("A tree of folders and files. At the top is the folder examples, with the note: the module "
       "github.com/tamnd/physics3-handbook/examples. Under it are the file go.mod and the folder F5. Under F5 are two "
       "folders: fall, marked package fall, holding fall.go and fall_test.go; and fallcsv, marked package main, a "
       "command, holding fallcsv.go. An arrow labelled tests runs from fall_test.go to fall.go, and an arrow "
       "labelled imports runs from fallcsv.go to the folder fall.")

DY = 0.34


def row(i):
    return 2.9 - DY * i


@figure("f5-01-module", size=(FULL, 2.6), aspect="auto", alt=ALT)
def module(c):
    entries = [  # depth, name, is a folder
        (0, "examples/", True), (1, "go.mod", False), (1, "F5/", True), (2, "fall/", True),
        (3, "fall.go", False), (3, "fall\\_test.go", False), (2, "fallcsv/", True), (3, "fallcsv.go", False)]
    xs = {}
    for i, (d, name, folder) in enumerate(entries):
        x, y = 0.2 + 0.5 * d, row(i)
        if d > 0:
            c.segment((x - 0.38, y), (x - 0.06, y), color="muted", width=style.CONSTR)
        if folder:
            c.rounded_rect(x - 0.04, y - 0.12, x + 0.12 + 0.11 * len(name), y + 0.12, 0.04, color="muted",
                           width=style.CONSTR, fill=tint("accent", 0.85))
        c.text((x, y), name, pos="right")
        xs[name] = (x, y)
    for parent, kids in (("examples/", ["go.mod", "F5/"]), ("F5/", ["fall/", "fallcsv/"]),
                         ("fall/", ["fall.go", "fall\\_test.go"]), ("fallcsv/", ["fallcsv.go"])):
        px, py = xs[parent]
        c.segment((px + 0.12, py - 0.13), (px + 0.12, xs[kids[-1]][1]), color="muted", width=style.CONSTR)
    c.text((2.6, row(0)), "module github.com/tamnd/physics3-handbook/examples", pos="right")
    c.text((2.6, row(6)), "package main, a command", pos="right")
    fx, fy = xs["fall.go"]
    tx, ty = xs["fall\\_test.go"]
    c.path([(tx + 1.45, ty), (tx + 1.75, ty), (tx + 1.75, fy), (fx + 0.95, fy)], color="ink", width=style.VECTOR,
           arrow="->")
    c.text((tx + 1.8, (ty + fy) / 2), "tests", pos="right")
    gx, gy = xs["fallcsv.go"]
    ax, ay = xs["fall/"]
    c.path([(gx + 1.25, gy), (4.7, gy), (4.7, ay - 0.05), (ax + 0.75, ay - 0.05)], color="ink", width=style.VECTOR,
           arrow="->")
    c.text((4.75, (gy + ay) / 2 - 0.2), "imports", pos="right")
    c.text((2.6, ay), "package fall", pos="above right")
