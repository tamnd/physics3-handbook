"""M2, Chapter 4, fig:cpl-mode-traces. x1(t) (top) and x2(t) (bottom) for the blocks of ex:cpl-modes (m = 0.50 kg,
k = 50 N/m, k_c = 10 N/m, so omega1 = 10.0 rad/s and omega2 = 11.83 rad/s) over 3 s. (a) Mode 1 with the amplitude
2 cm: x1 = x2 = 2 cm cos(omega1 t). (b) Mode 2 with the amplitude 2 cm: x1 = -x2 = 2 cm cos(omega2 t)."""

import numpy as np

from _m2_04 import modes
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Four graphs of displacement in centimetres against time from 0 to 3 seconds. Left column, mode 1: x 1 and "
       "x 2 are the same cosine of amplitude 2 centimetres, with about 4.8 swings in 3 seconds. Right column, mode "
       "2: x 1 is a cosine of amplitude 2 centimetres with about 5.6 swings in 3 seconds, and x 2 is the same curve "
       "upside down.")

W1, W2 = modes(50.0, 10.0, 0.5)


@figure("m2-04-mode-traces", size=(FULL, 3.2), alt=ALT)
def mode_traces(c):
    c.view(0, 10.6, 0, 6.4)
    t = np.linspace(0, 3, 900)
    cols = ((0.9, "(a) mode 1", 2 * np.cos(W1 * t), 2 * np.cos(W1 * t)),
            (6.2, "(b) mode 2", 2 * np.cos(W2 * t), -2 * np.cos(W2 * t)))
    for x0, title, a, b in cols:
        for (y0, y1), data, name in (((3.6, 5.6), a, "x_1"), ((0.4, 2.4), b, "x_2")):
            f = ph.Frame(c, (0, 3), (-2.6, 2.6), box=(x0, y0, x0 + 3.6, y1))
            f.axes("t", name, "s", "cm", xticks=[0, 1, 2, 3], yticks=[-2, 0, 2], xat=-2.6, grid=False,
                   xticklabels=["", "1", "2", "3"])
            f.curve((t, data), color="ink", width=1.0)
        c.text((x0 + 1.8, 6.3), title, pos="center")
