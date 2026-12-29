"""Q2, Chapter 10, fig:idp-helium-levels. The levels 1s nl of helium with n = 2 to 4, from data/Q2/nist-he-levels.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near, rows  # noqa: E402

LEVEL = {}
for r in rows("Q2/nist-he-levels/extract/he-levels.csv"):
    if "." in r["configuration"]:
        LEVEL.setdefault((r["configuration"][3:], int(r["term"][0])), []).append(float(r["level_eV"]))
LEVEL = {k: sum(v) / len(v) for k, v in LEVEL.items()}
LIMIT = 24.5874
assert near(LEVEL["2s", 1] - LEVEL["2s", 3], 0.796, 5e-4) and near(LEVEL["2p", 1] - LEVEL["2p", 3], 0.254, 5e-4)
assert near(LEVEL["3d", 1] - LEVEL["3d", 3], 0.0004, 5e-5) and near(LIMIT - 13.606 / 4, 21.186, 5e-4)
COL = {(1, "s"): 0.4, (1, "p"): 1.6, (1, "d"): 2.8, (3, "s"): 4.5, (3, "p"): 5.7, (3, "d"): 6.9}
ALT = ("Levels between 19.8 and 24.6 electronvolts in three groups. Singlet: 2s at 20.6, 2p at 21.2, and the levels of n equal "
       "to 3 and 4 near 23.0 and 23.7. Triplet, in red: 2s at 19.8, 2p at 21.0, 3s at 22.7, and the others almost as in the "
       "singlet group. An arrow marks the 0.80 electronvolts between the two levels 2s. Grey lines for hydrogen lie at 21.2, "
       "23.1 and 23.7. A dashed line at the top marks the limit.")


@figure("q2-10-helium-levels", size=(FULL, 3.3), alt=ALT)
def levels(c):
    g = ph.Frame(c, (0, 10), (19.5, 25), box=(0, 0, 10, 5.4))
    g.axes("", "E", "", "eV", xticks=(), yticks=range(20, 26), over=(0, 0.3), grid=False)
    c.segment(g(0, LIMIT), g(10, LIMIT), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(10, LIMIT), "limit", pos="right", color="muted")
    for (nl, spin), e in LEVEL.items():
        if nl[1] == "f":
            continue
        x, color = COL[spin, nl[1]], "ink" if spin == 1 else "accent"
        c.segment(g(x, e), g(x + 0.9, e), color=color, width=style.CURVE)
        if nl[0] in "23":
            c.text(g(x + 0.45, e), nl, pos="below", color=color, gap=2)
    for n in (2, 3, 4):
        e = LIMIT - 13.606 / n ** 2
        c.segment(g(8.6, e), g(9.7, e), color="muted", width=style.CURVE)
        if n < 4:
            c.label(g(9.15, e), f"n={n}", pos="below", color="muted", gap=2)
    s = LEVEL["2s", 1]
    c.segment(g(1.3, s), g(5.2, s), color="muted", width=style.CTRL, dash="dashed")
    c.arrow(g(4.95, LEVEL["2s", 3]), g(4.95, s), color="ink", width=style.CTRL, both=True)
    c.text(g(4.95, 20.2), "0.80 eV", pos="right", gap=4)
    for x, name, color in ((2.05, "singlet", "ink"), (6.15, "triplet", "accent"), (9.15, "hydrogen", "muted")):
        c.text(g(x, 25), name, color=color)
