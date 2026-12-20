"""M2, Chapter 3, fig:rsn-exr-split (exr:rsn-read-split). A floor with a tuned damper that has no dashpot.

A floor with the natural frequency 2.00 Hz and Q = 50, driven by a shaker. Dashed: the floor on its own, a peak of 50 at
2.00 Hz. Solid: the same floor with a damper of mass ratio 0.05 tuned to 2.00 Hz and no dashpot. The peaks are at
u^2 = 1 + r/2 -+ sqrt(r + r^2/4) = 0.800 and 1.250, so at 1.789 Hz and 2.236 Hz, of heights 55.9 and 44.7, and the
amplitude is zero at 2.00 Hz. The reader finds r from the two peaks: (f+^2 - f-^2)/f_s^2 = 2 sqrt(r + r^2/4).
"""

import numpy as np
from _m2_03b import tmd

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS, R, QS = 2.00, 0.05, 50.0
F = np.linspace(1.5, 2.5, 5001)
X0, X1 = tmd(F / FS, 0.0, QS, 1.0, 0.0), tmd(F / FS, R, QS, 1.0, 0.0)
PEAKS = [F[i] for i in range(1, len(F) - 1) if X1[i] > X1[i - 1] and X1[i] > X1[i + 1]]
assert [round(p, 3) for p in PEAKS] == [1.789, 2.236] and abs(X1.max() - 55.9) < 0.1

ALT = ("A graph of the amplitude of a floor, from 0 to 60, against the frequency of the shaker, from 1.5 to 2.5 "
       "hertz, on a grid of 0.05 hertz and 5 units. A dashed curve, the floor on its own, has one spike of 50 at 2.0 "
       "hertz. A solid curve, the floor with a damper, falls to zero at 2.0 hertz and has two spikes, one of "
       "about 56 a little below 1.8 hertz and one of about 45 a little above 2.2 hertz.")


@figure("m2-03-exr-split", size=(FULL, 2.6), alt=ALT)
def exr_split(c):
    f = ph.Frame(c, (1.5, 2.5), (0, 60), box=(0, 0, 8.4, 3.2))
    xt = [round(1.5 + 0.05 * k, 2) for k in range(21)]
    yt = list(range(0, 61, 5))
    f.axes(r"f", r"X/(F_0/K)", xunit="Hz", xticks=xt, xticklabels=[f"{x:.1f}" if k % 2 == 0 else "" for k, x in
                                                                     enumerate(xt)],
           yticks=yt, yticklabels=[str(y) if y % 20 == 0 else "" for y in yt], over=0.2)
    f.curve((F, X0), color="muted", dash="dashed")
    f.curve((F, X1), color="series1")
    c.text(f(2.02, 50), "floor on its own", pos="right", color="mutedtext", size="small")
    c.text(f(2.27, 30), "with the damper", pos="right", color="series1", size="small")
