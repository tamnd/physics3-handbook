"""M2, Chapter 2, fig:dmp-exr-which-law. Three decays to name (exr:dmp-which-law).

The amplitudes every 10 s of three oscillators released at 100 mm. Record 1: dry friction, 100 - 2 t mm. Record 2:
quadratic drag, 100/(1 + t/20) mm, kappa = 5e-4 1/(mm s). Record 3: linear drag, 100 (0.7)^(t/10) mm, gamma =
2 ln(1/0.7)/10 = 0.0713 1/s. The values are those of the table of the exercise.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = [0, 10, 20, 30, 40]
R1 = [100, 80, 60, 40, 20]
R2 = [100, 66.7, 50.0, 40.0, 33.3]
R3 = [100, 70.0, 49.0, 34.3, 24.0]
assert all(abs(r - 100 / (1 + t / 20)) < 0.05 for t, r in zip(T, R2, strict=True))
assert all(abs(r - 100 * 0.7 ** (t / 10)) < 0.05 for t, r in zip(T, R3, strict=True))
assert round(2 * math.log(1 / 0.7) / 10, 4) == 0.0713

ALT = ("A graph of amplitude in millimetres, from 0 to 100, against time in seconds, from 0 to 40. Three sets of "
       "five dots, joined by thin lines, all start at 100 millimetres. Record 1 falls in a straight line to 20 at "
       "40 seconds. Record 2 falls fast at first and then slowly, to 33 at 40 seconds. Record 3 falls between "
       "them, to 24 at 40 seconds.")


@figure("m2-02-exr-which-law", size=(FULL, 2.6), alt=ALT)
def exr_which_law(c):
    f = ph.Frame(c, (0, 40), (0, 105), box=(0, 0, 4.4, 2.4))
    f.axes("t", "A", "s", "mm", xticks=T, yticks=[0, 20, 40, 60, 80, 100], over=0.2)
    for k, (rec, col) in enumerate(((R1, "series1"), (R2, "series2"), (R3, "series3")), start=1):
        f.curve((T, rec), color=col, width=style.CONSTR)
        for t, a in zip(T, rec, strict=True):
            f.point(t, a, color=col, r=2.0)
        pos = "below right" if k == 1 else "right"
        c.label(f(40, rec[-1]), f"\\text{{record {k}}}", pos=pos, color=col, size="footnotesize", gap=4)
