"""F1, Chapter 1, fig:fer-water-trees. Two trees for the water of a city of one million people (ex:fer-city-water).

Tree A goes by the people: the use at home of each person times the ratio of the city to the homes. Tree B goes by the
pipes: the number of large pipes, the area of each from its diameter, the speed of the water and one day. The values
are the geometric means of the bounds of the text.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import R, U, box, gm, join

P = 1.0e6
QA = P * U * R / 1000                    # m^3 in a day
N, D, V = 2, gm(1, 2), gm(1, 3)
A = math.pi * D**2 / 4
QB = N * A * V * 86400
assert round(QA, -4) == 3.7e5 and round(QB, -4) == 4.7e5 and round(A, 2) == 1.57

ALT = ("Two trees of boxes side by side. Tree a: the top box, in the accent, reads: water in a day, Q_A = P u r, 3.7 "
       "times 10 to the 5 cubic metres. Below it, two boxes read: use at home, 100 to 300 L, u = 173 L; and city to "
       "homes, 1.5 to 3, r = 2.12. Tree b: the top box, in the accent, reads: water in a day, Q_B = n A v Delta t, "
       "4.7 times 10 to the 5 cubic metres. Below it, three boxes read: large pipes, 1 to 4, n = 2; area of a pipe, "
       "A = pi d squared over 4, 1.57 square metres; water speed, 1 to 3 m/s, v = 1.73 m/s. Under the area box, one "
       "box reads: diameter, 1 to 2 m, d = 1.41 m.")


@figure("f1-01-water-trees", size=(FULL, 2.4), panels=2, ratios=(2, 3), alt=ALT)
def water_trees(a, b):
    ra = box(a, 0, 0, 1.75, ["water in a day", "$Q_A = P u r$", f"${QA / 1e5:.1f} \\times 10^{{5}}\\ \\mathrm{{m^3}}$"],
             root=True)
    for i, lines in enumerate([["use at home", "100 to 300 L", f"$u = {U:.0f}$ L"],
                               ["city to homes", "1.5 to 3", f"$r = {R:.2f}$"]]):
        join(a, ra, box(a, -0.5 + 1.0 * i, -0.82, 0.94, lines))
    a.caption = "by the people"
    rb = box(b, 0, 0, 1.75, ["water in a day", "$Q_B = n A v \\Delta t$",
                             f"${QB / 1e5:.1f} \\times 10^{{5}}\\ \\mathrm{{m^3}}$"], root=True)
    kids = [["large pipes", "1 to 4", f"$n = {N}$"], ["area of a pipe", "$A = \\pi d^2/4$", f"${A:.2f}\\ \\mathrm{{m^2}}$"],
            ["water speed", "1 to 3 m/s", f"$v = {V:.2f}$ m/s"]]
    boxes = [box(b, -1.0 + 1.0 * i, -0.82, 0.94, lines) for i, lines in enumerate(kids)]
    for k in boxes:
        join(b, rb, k)
    join(b, boxes[1], box(b, 0, -1.64, 0.94, ["diameter", "1 to 2 m", f"$d = {D:.2f}$ m"]))
    b.caption = "by the pipes"
