"""F1, Chapter 1, fig:fer-exr-fuel-tree. An empty tree for the petrol of the cars of a country: a root and three
leaves, each with an empty place for the value and for the unit.
"""

from phb.figlib import WIDE, figure

from _f1_01 import LINE, box, join

LEAVES = [["cars for", "each person"], ["distance of a", "car in a year"], ["petrol for", "each 100 km"]]

ALT = ("A tree of four boxes. The top box, in the accent, reads: petrol in a year. Three boxes below it read: cars "
       "for each person; distance of a car in a year; petrol for each 100 km. Each box has two empty lines, marked "
       "value and unit. A line joins each lower box to the top box.")


def node(c, x, y, w, lines, root=False):
    n = len(lines) + 2
    b = box(c, x, y, w, [], root=root, h=n * LINE + 0.12, empty=True)
    for i in range(n):
        yy = y + LINE * ((n - 1) / 2 - i)
        if i < len(lines):
            c.text((x, yy), lines[i], pos="center")
        else:
            c.text((x - w / 2 + 0.08, yy), ("value", "unit")[i - len(lines)], pos="right")
            c.path([(x - w / 2 + 0.48, yy - 0.06), (x + w / 2 - 0.08, yy - 0.06)], color="muted", width=0.4)
    return b


@figure("f1-01-exr-fuel-tree", size=(WIDE, 2.0), alt=ALT)
def fuel_tree(c):
    root = node(c, 0, 0, 1.3, ["petrol in a year"], root=True)
    for i, lines in enumerate(LEAVES):
        join(c, root, node(c, -1.35 + 1.35 * i, -1.0, 1.2, lines))
