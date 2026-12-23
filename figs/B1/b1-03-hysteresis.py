"""B1, Chapter 3, fig:bnc-hysteresis, Section 2 (where the energy goes). The force of the floor F = k x + b dx/dt
against the squash x for the model tennis ball of ex:bnc-tennis-contact (module _b1_03). The upper branch is the
squash (dx/dt > 0) and the lower branch the spring back. The area inside the loop is the work lost, which the
program checks against (1 - e^2) m v^2 / 2 = 0.629 J."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_03 import E, F, LOSS, X, XD

LOOP = -float(np.sum(0.5 * (F[1:] + F[:-1]) * np.diff(X)))      # minus the integral of F dx round the path
assert abs(abs(LOOP) - LOSS) < 2e-3 and abs(abs(LOOP) - 0.629) < 2e-3 and round(1 - E ** 2, 2) == 0.44
I_TURN = int(np.argmax(X))
assert np.all(XD[:I_TURN] > 0) and np.all(XD[I_TURN + 1:] < 0)

XS, FS = 1000 * X, F
UP = list(zip(XS[:I_TURN + 1], FS[:I_TURN + 1]))
DOWN = list(zip(XS[I_TURN:], FS[I_TURN:]))

ALT = ("A graph of the force F in newtons, from minus 50 to 250, against the squash x in millimetres, from 0 to 10. "
       "A closed loop: the upper branch starts near 49 newtons at zero squash and rises to near 236 newtons close to "
       "9 millimetres; the lower branch comes back from the turn near 9.4 millimetres and ends below zero at zero "
       "squash. Arrows mark the squash on the upper branch and the spring back on the lower one. The inside of the "
       "loop is shaded.")


@figure("b1-03-hysteresis", size=(3.6, 2.4), aspect="auto", alt=ALT)
def hysteresis(c):
    ph.plot_frame(c, 0, 10, -50, 250, x="x", xunit="mm", y="F", yunit="N", xticks=[0, 2, 4, 6, 8, 10],
                  yticks=[0, 100, 200])
    c.segment((0, 0), (10, 0), color="muted", width=0.4)
    c.region(UP + DOWN[1:], color="accent")
    c.curve(UP, color="accent")
    c.curve(DOWN, color="accent")
    k1, k2 = int(0.45 * I_TURN), I_TURN + int(0.55 * (len(XS) - I_TURN))
    c.arrow(UP[k1], UP[k1 + 40], color="accent")
    c.arrow(DOWN[k2 - I_TURN], DOWN[k2 - I_TURN + 40], color="accent")
    c.text(UP[k1], "squash", pos="above left")
    c.text(DOWN[k2 - I_TURN], "spring back", pos="below right")
