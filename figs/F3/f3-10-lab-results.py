"""F3, Chapter 10, fig:mtx-lab-results. The simulated readings of @lab:mtx-network against the currents of the system.

The readings are those of the table of the lab: the resistance R and the voltage V of each resistor, and the voltage
9.42 V of the battery under load. The current as read is V/R. The system of @eq:mtx-opening-system, built with the
measured resistances and the measured voltage of the battery, gives the loop currents 3.729, 2.524, 4.554, 4.772 and
6.640 mA (asserted), and so the current in each resistor. The eight differences are between -0.51 and -0.24 percent,
with the mean -0.38 percent (asserted). The model with the marked resistances and the same battery differs by up to
-2.5 percent for R1 to R7, and by +10.4 percent for R8 (asserted). (a) The current as read against the current of
the system, with the line y = x. (b) The difference in percent for each resistor, for the two models.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

KEYS = ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
MARKED = dict(R1=1.0, R2=2.2, R3=1.5, R4=3.3, R5=4.7, R6=1.0, R7=2.2, R8=6.8)
RM = dict(R1=0.990, R2=2.27, R3=1.471, R4=3.40, R5=4.71, R6=1.013, R7=2.22, R8=6.61)     # kOhm, as read
VM = dict(R1=3.68, R2=5.70, R3=3.06, R4=6.33, R5=4.89, R6=1.218, R7=4.49, R8=1.432)      # V, as read
EM = 9.42                                                                                # V, the battery under load


def matrix(r):
    return np.array([
        [r["R1"] + r["R5"] + r["R6"], -r["R6"], 0, -r["R5"], 0],
        [-r["R6"], r["R6"] + r["R2"] + r["R7"], -r["R7"], 0, 0],
        [0, -r["R7"], r["R7"] + r["R3"] + r["R8"], -r["R8"], -r["R3"]],
        [-r["R5"], 0, -r["R8"], r["R5"] + r["R8"] + r["R4"], -r["R4"]],
        [0, 0, -r["R3"], -r["R4"], r["R4"] + r["R3"]]])


def branch(i):
    """The current in each resistor, in the direction it flows (R8 from the centre to the lower left corner)."""
    i1, i2, i3, i4, i5 = i
    return np.array([i1, i2, i5 - i3, i5 - i4, i4 - i1, i1 - i2, i3 - i2, i4 - i3])


READ = np.array([VM[k] / RM[k] for k in KEYS])
IC = np.linalg.solve(matrix(RM), [0, 0, 0, 0, EM])
SYS = branch(IC)
MOD = branch(np.linalg.solve(matrix(MARKED), [0, 0, 0, 0, EM]))
D_SYS = 100 * (READ - SYS) / SYS
D_MOD = 100 * (READ - MOD) / MOD
assert np.allclose(IC, (3.729, 2.524, 4.554, 4.772, 6.640), atol=5e-4)
assert np.allclose(np.round(D_SYS, 2), (-0.31, -0.50, -0.27, -0.34, -0.46, -0.24, -0.39, -0.51))
assert round(D_SYS.mean(), 2) == -0.38
assert np.allclose(np.round(D_MOD, 2), (-1.05, -2.46, -0.82, -2.07, -1.20, 1.70, -0.70, 10.36))

ALT = ("Simulated readings, two graphs. (a) The current as read, in milliamperes from 0 to 4, against the current "
       "of the system, on the same scale. Eight dots in the accent colour, one for each resistor, lie on the "
       "dashed line y equals x; the lowest is R8 at 0.22 milliamperes. (b) The difference between the reading and "
       "the computed current, in percent, from minus 4 to 11, for the resistors R1 to R8. The accent dots of the "
       "system with the measured resistances all lie a little below zero, between minus 0.5 and minus 0.2. The "
       "hollow dots of the model with the marked resistances spread from minus 2.5 to 1.7, and the dot of R8 is "
       "far above at 10.4.")


@figure("f3-10-lab-results", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0, 4.2), (0, 4.2), box=(0, 0, 2.4, 2.4))
    f.axes(r"I_\text{system}", r"I_\text{read}", "mA", "mA", xticks=[0, 1, 2, 3, 4], yticks=[1, 2, 3, 4],
           over=0.25)
    f.curve(lambda x: x, 0, 4.2, color="muted", width=style.CONSTR, dash="dashed")
    for k, x, y in zip(KEYS, SYS, READ):
        f.point(x, y, color="accent")
    a.label(f(SYS[7], READ[7]), "R_8", pos="right", size="footnotesize", gap=4)
    a.label(f(SYS[0], READ[0]), "R_1", pos="left", size="footnotesize", gap=4)
    a.text(f(3.0, 1.0), "simulated", pos="center", size="footnotesize", gap=0)
    a.text(f(3.0, 0.6), "readings", pos="center", size="footnotesize", gap=0)
    a.caption = "read against computed"

    g = ph.Frame(b, (0.3, 8.7), (-4.2, 11), box=(0, 0, 3.0, 2.4))
    g.axes("", r"\text{difference}\;(\text{percent})", "", "", xticks=range(1, 9),
           xticklabels=[f"R_{k}" for k in range(1, 9)], yticks=[-2, 0, 2, 4, 6, 8, 10], over=0.25)
    b.path([g(0.3, 0), g(8.7, 0)], color="muted", width=style.CONSTR, dash="dashed")
    for k in range(8):
        g.point(k + 1, D_MOD[k], hollow=True, r=2.2)
        g.point(k + 1, D_SYS[k], color="accent")
    b.label(g(8, D_MOD[7]), "+10.4", pos="left", size="footnotesize", gap=4)
    b.text(g(3.4, 6.5), "marked values", pos="center", size="footnotesize", halo=True)
    b.text(g(4.6, -3.4), "measured values", pos="center", size="footnotesize", color="accent", halo=True)
    b.caption = "the difference"
