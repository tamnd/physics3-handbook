"""M2, Chapter 6, fig:weq-exr-read, for exr:weq-read-wave. A snapshot and a history of one harmonic wave to read.

y = A sin(kx + omega t) with A = 1.5 cm, lambda = 0.80 m and T = 0.20 s, so the wave moves to -x at
v = lambda/T = 4.0 m/s (assert). (a) The snapshot at t = 0 is A sin kx. (b) The history at x = 0 is A sin omega t.
The reader finds the direction from the signs: a wave to +x with this snapshot would give -A sin omega t at x = 0.
"""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

A, LAM, T = 1.5, 0.80, 0.20
K, W = 2 * math.pi / LAM, 2 * math.pi / T
assert abs(W / K - 4.0) < 1e-12

ALT = ("(a) The displacement y in centimetres against the place x in metres at the time zero, from 0 to 1.6 metres, "
       "with a fine grid. A sine curve starts at zero, rises to 1.5 centimetres at 0.2 metres, and repeats every 0.8 "
       "metres. (b) The displacement at the place zero against the time t in seconds, from 0 to 0.4 seconds. A sine "
       "curve starts at zero, rises to 1.5 centimetres at 0.05 seconds, and repeats every 0.2 seconds.")


def ticklabels(ts, every):
    return [f"{t:g}" if k % every == 0 else "" for k, t in enumerate(ts)]


@figure("m2-06-exr-read", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def read(a, b):
    yt = [y / 2 for y in range(-4, 5)]
    yl = [f"{y:g}" if abs(y - round(y)) < 1e-9 else "" for y in yt]
    f = ph.Frame(a, (0, 1.6), (-2.0, 2.0), box=(0, 0, 3.4, 1.8))
    xt = [k / 10 for k in range(17)]
    f.axes("x", "y", "m", "cm", xticks=xt, xticklabels=ticklabels(xt, 4), yticks=yt, yticklabels=yl)
    f.curve(lambda x: A * math.sin(K * x), 0, 1.6, color="ink", width=1.5)
    a.caption = "at $t = 0$"

    g = ph.Frame(b, (0, 0.4), (-2.0, 2.0), box=(0, 0, 3.4, 1.8))
    tt = [k / 40 for k in range(17)]
    g.axes("t", "y", "s", "cm", xticks=tt, xticklabels=ticklabels(tt, 4), yticks=yt, yticklabels=yl)
    g.curve(lambda t: A * math.sin(W * t), 0, 0.4, color="ink", width=1.5)
    b.caption = "at $x = 0$"
