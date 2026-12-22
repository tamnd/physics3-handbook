"""F1, Chapter 1, fig:fer-exr-bad-tree. A student's tree for the teachers of a city of one million people, with one
box joined in the wrong way: the root multiplies all four boxes, so the pupils in a class multiply instead of divide.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import box, gm, join, spread

LEAVES = [("people", "known: $10^{6}$", "person"), ("pupils per person", "0.15 to 0.2", "pupil/person"),
          ("pupils in a class", "25 to 40", "pupil/class"), ("teachers per class", "1 to 1.5", "teacher/class")]
# the fixed tree of the solution
_n = 1e6 * gm(0.15, 0.2) / gm(25, 40) * gm(1, 1.5)
_s = math.sqrt(spread(0.15, 0.2) ** 2 + spread(25, 40) ** 2 + spread(1, 1.5) ** 2)
assert round(_n, -2) == 6700 and abs(_s - 0.342) < 0.001

ALT = ("A tree of boxes. The top box, in the accent, reads: teachers in the city, the product of the four boxes. "
       "Four boxes below it read: people, known, 10 to the 6, unit person; pupils per person, 0.15 to 0.2, unit "
       "pupil per person; pupils in a class, 25 to 40, unit pupil per class; teachers per class, 1 to 1.5, unit "
       "teacher per class. A line joins each of the four boxes to the top box.")


@figure("f1-01-exr-bad-tree", size=(FULL, 1.75), alt=ALT)
def bad_tree(c):
    root = box(c, 0, 0, 2.3, ["teachers in the city", "the product of the four boxes"], root=True)
    for i, (name, bounds, unit) in enumerate(LEAVES):
        b = box(c, -1.89 + 1.26 * i, -0.95, 1.18, [name, bounds, f"unit: {unit}"])
        join(c, root, b)
