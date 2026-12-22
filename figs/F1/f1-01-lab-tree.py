"""F1, Chapter 1, fig:fer-lab-tree. The tree of lab:fer-water-day for a home of four people, made before any reading.

The water of the home in a day is four times the water of one person; the water of one person is the water of the
toilet (flushes in a day times litres of a flush) divided by the share of the toilet. Each leaf has its bounds and their
geometric mean; the root has the range of the factor of uncertainty.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import box, gm, join, spread

PEOPLE = 4
LEAVES = {"flushes": (4, 8), "litres": (6, 12), "share": (0.20, 0.35)}
FL, LI, SH = (gm(a, b) for a, b in LEAVES.values())
TOILET = FL * LI                                            # 48 L
U = TOILET / SH                                             # 181 L
V = PEOPLE * U                                              # 726 L
F = math.exp(math.sqrt(sum(spread(a, b) ** 2 for a, b in LEAVES.values())))
assert round(U) == 181 and round(V) == 726 and round(F, 2) == 1.76 and round(TOILET) == 48
assert round(V / F) == 413 and round(V * F) == 1276

ALT = ("A tree of boxes. The top box, in the accent, reads: water of the home in a day, V = 4u = 726 L, 413 to 1276 L. "
       "Below it, two boxes read: people, 4; and water of one person, toilet / share, u = 181 L. Below the box of one "
       "person, two boxes read: water of the toilet, flushes times litres, 48 L; and share of the toilet, 0.20 to 0.35, "
       "0.265. Below the box of the toilet, two boxes read: flushes in a day, 4 to 8, 5.66; and litres of a flush, 6 to "
       "12 L, 8.49 L.")


@figure("f1-01-lab-tree", size=(FULL, 3.0), alt=ALT)
def lab_tree(c):
    root = box(c, 0.2, 0, 2.3, ["water of the home in a day", f"$V = 4u = {V:.0f}$ L",
                                f"{V / F:.0f} to {V * F:.0f} L"], root=True)
    people = box(c, -1.3, -0.85, 1.1, ["people", "$4$"])
    one = box(c, 1.0, -0.85, 1.7, ["water of one person", "toilet / share", f"$u = {U:.0f}$ L"])
    join(c, root, people)
    join(c, root, one)
    toilet = box(c, 0.25, -1.75, 1.5, ["water of the toilet", "flushes times litres", f"${TOILET:.0f}$ L"])
    share = box(c, 1.95, -1.75, 1.35, ["share of the toilet", "0.20 to 0.35", f"${SH:.3f}$"])
    join(c, one, toilet)
    join(c, one, share)
    for x, lines in ((-0.45, ["flushes in a day", "4 to 8", f"${FL:.2f}$"]),
                     (0.95, ["litres of a flush", "6 to 12 L", f"${LI:.2f}$ L"])):
        join(c, toilet, box(c, x, -2.65, 1.3, lines))
