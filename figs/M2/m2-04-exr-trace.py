"""M2, Chapter 4, fig:cpl-exr-trace. The record for exr:cpl-trace: x1(t) of one of two equal coupled pendulums that
starts alone at 4 cm, over 90 s, with omega1 = 3.927 rad/s (L = 0.636 m) and eps = 0.04, so omega2 = omega1
sqrt(1.08) = 4.081 rad/s, the fast period 2 pi/omegabar = 1.57 s and the beat period 2 pi/(omega2 - omega1) = 40.8
s. A light grid every 5 s helps the reader to read the times."""

import numpy as np

from _m2_04 import motion
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the displacement x 1 in centimetres against time from 0 to 90 seconds. Fast swings of 4 "
       "centimetres at the start shrink to zero near 20 seconds, grow back to 4 centimetres near 41 seconds, "
       "shrink to zero near 61 seconds, and grow again toward 82 seconds.")

W1 = 3.927
W2 = W1 * np.sqrt(1.08)


@figure("m2-04-exr-trace", size=(FULL, 2.1), alt=ALT)
def exr_trace(c):
    c.view(0, 10.6, 0, 4.2)
    f = ph.Frame(c, (0, 90), (-5, 5), box=(1.0, 0.4, 9.6, 3.8))
    f.axes("t", "x_1", "s", "cm", xticks=list(range(0, 91, 10)), yticks=[-4, -2, 0, 2, 4], xat=-5)
    for x in range(5, 90, 10):
        c.path([f(x, -5), f(x, 5)], color="light", width=0.3)
    t = np.linspace(0, 90, 6000)
    x1, _ = motion(t, 4.0, 0.0, W1, W2)
    f.curve((t, x1), color="ink", width=0.5)
