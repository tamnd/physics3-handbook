"""Q2, Chapter 5, fig:brk-rules. The six rules in the order of their use.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

assert near(1, 1, 9)
BOX = {"state": (0.0, 1.5), "time": (2.35, 1.95), "question": (5.15, 1.8), "result": (7.8, 1.95)}
ALT = ("Four boxes in a row, joined by arrows. State, with rule 1. It moves, with rule 6. A question, with rule 2. A "
       "result by chance, with the rules 3 and 4. From the last box an arrow marked new state, with rule 5, runs back "
       "under the row to the box in which the state moves.")
TEXT = {"state": ("a state", r"\lvert\psi\rangle", "rule 1"), "time": ("it moves", r"\hat{H}", "rule 6"),
        "question": ("a question", r"\hat{A}", "rule 2"), "result": ("a result", r"a_n", "rules 3 and 4")}


@figure("q2-05-rules", size=(FULL, 1.7), alt=ALT)
def rules(c):
    for name, (x, wide) in BOX.items():
        c.region([(x, 0), (x + wide, 0), (x + wide, 1.25), (x, 1.25)], color="accent" if name == "result" else "muted",
                 k=0.85, edge="ink")
        head, sign, rule = TEXT[name]
        c.text((x + wide / 2, 0.92), head, pos="center", size="footnotesize")
        c.label((x + wide / 2, 0.42), sign, pos="center")
        c.text((x + wide / 2, 1.25), rule, pos="above", size="footnotesize", gap=3)
    for p, q in (("state", "time"), ("time", "question"), ("question", "result")):
        c.arrow((BOX[p][0] + BOX[p][1] + 0.08, 0.62), (BOX[q][0] - 0.08, 0.62), color="ink", width=style.VECTOR)
    x0, x1 = 7.8 + 0.97, 2.35 + 0.97
    c.path([(x0, -0.05), (x0, -0.6), (x1, -0.6)], color="accent", width=style.VECTOR)
    c.arrow((x1, -0.6), (x1, -0.05), color="accent", width=style.VECTOR)
    c.text(((x0 + x1) / 2, -0.6), "the new state, rule 5", pos="above", size="footnotesize", gap=3)
    c.view(-0.1, 9.85, -0.8, 1.7)
