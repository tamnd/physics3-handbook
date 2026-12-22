"""F1, Chapter 3, fig:dim-column-sum. Two steps of columns of exponents of L, M and T: a force (1, 1, -2) times a
length (1, 0, 0) is an energy (2, 1, -2), and the energy divided by a time (0, 0, 1) is a power (2, 1, -3). The
columns that result are in the accent; the others are grey.
"""

from phb.figlib import WIDE, figure

from _f1_03 import QUANTITIES, colbars

Q = QUANTITIES
assert tuple(a + b for a, b in zip(Q["force"], Q["length"])) == Q["energy"]
assert tuple(a - b for a, b in zip(Q["energy"], Q["time"])) == Q["power"]

ALT = ("Five groups of three bars in a row, for L, M and T, with signs between them: force 1, 1, minus 2, times "
       "length 1, 0, 0, equals energy 2, 1, minus 2, divided by time 0, 0, 1, equals power 2, 1, minus 3. The groups "
       "of the energy and the power are in the accent; the force, the length and the time are grey.")


@figure("f1-03-column-sum", size=(WIDE, 1.7), alt=ALT)
def column_sum(c):
    xs = [0.4, 1.25, 2.1, 2.95, 3.8]
    for x, n, col in zip(xs, ["force", "length", "energy", "time", "power"],
                         ["muted", "muted", "accent", "muted", "accent"]):
        colbars(c, x, 0.5, Q[n], n, step=0.17, color=col)
    for x, s in zip([(a + b) / 2 for a, b in zip(xs, xs[1:])], [r"\times", "=", r"\div", "="]):
        c.label((x, 0.5), s, pos="center", gap=0)
