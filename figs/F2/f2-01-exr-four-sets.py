"""F2, Chapter 1, fig:msr-exr-four-sets. Five readings of a 100.0 g reference on each of four scales P, Q, R, S.

The readings are those of the exercise. Readings that repeat on one scale are drawn one above the other. The program
checks the means, 100.00, 102.04, 100.04 and 102.42 g, and that every reading lies between 98 g and 105 g.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

SETS = {"P": (100.1, 99.9, 100.0, 100.1, 99.9), "Q": (102.1, 102.0, 102.2, 101.9, 102.0),
        "R": (98.5, 101.6, 100.4, 99.1, 100.6), "S": (103.5, 100.9, 102.2, 104.1, 101.4)}
MEANS = {k: sum(v) / len(v) for k, v in SETS.items()}
assert [round(MEANS[k], 2) for k in "PQRS"] == [100.0, 102.04, 100.04, 102.42]
assert all(98 <= x <= 105 for v in SETS.values() for x in v)

M0, M1, W, DY = 98.0, 105.0, 3.5, 0.36

ALT = ("Four horizontal lines labelled P, Q, R and S, one above the other, over a mass axis from 98 g to 105 g, with a "
       "dashed vertical line at 100.0 g. Each line has five dots. P: 99.9 and 100.1 twice each and 100.0, all close to "
       "the dashed line. Q: 101.9, 102.0 twice, 102.1 and 102.2, close together about 2 g to the right of it. R: 98.5, "
       "99.1, 100.4, 100.6 and 101.6, spread on both sides of it. S: 100.9, 101.4, 102.2, 103.5 and 104.1, spread "
       "to the right of it.")


def X(m):
    return (m - M0) * W / (M1 - M0)


@figure("f2-01-exr-four-sets", size=(4.7, 2.2), alt=ALT)
def four_sets(c):
    n = len(SETS)
    for k, (name, vals) in enumerate(SETS.items()):
        y = (n - k) * DY
        c.segment((X(M0), y), (X(M1), y), color="light", width=style.GRID)
        c.label((X(M0) - 0.08, y), name, pos="left", gap=1.0)
        seen = {}
        for v in vals:
            j = seen.get(v, 0)
            seen[v] = j + 1
            c.point((X(v), y + 0.09 * j), color="ink", r=2.0)
    c.segment((X(100), 0.0), (X(100), (n + 0.5) * DY), color="ink", width=style.CTRL, dash="dashed")
    c.label((X(100), (n + 0.5) * DY), r"100.0\ \mathrm{g}", pos="above", gap=1.5)
    c.path([(X(M0), 0.0), (X(M1) + 0.12, 0.0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(98, 106):
        c.tick((X(t), 0.0), (0, 1))
        c.label((X(t), 0.0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(M1) + 0.12, 0.0), ph.quantity("m", "g"), pos="right", gap=3)
