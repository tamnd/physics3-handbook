"""F3, Chapter 13, fig:sod-exr-lag. The force and the position of a driven oscillator, for exr:sod-lag-read.

A drive at 50 Hz on an oscillator with Q = 5 and omega/omega0 = r = 0.90499, the positive root of r^2 + r/Q - 1 = 0,
so that the lag is phi = pi/4. Top: the force F = 2 N cos(omega t) (muted). Bottom: the position x = 3.91 mm
cos(omega t - pi/4) (accent), for F0/k = 1 mm, X = 1/sqrt((1 - r^2)^2 + (r/Q)^2) mm. Both from 0 to 40 ms on a grid
of 2.5 ms; the peaks of x come 2.5 ms after those of F.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

QF, W = 5.0, 2 * math.pi * 50
R = (-1 / QF + math.sqrt(1 / QF ** 2 + 4)) / 2
X = 1 / math.sqrt((1 - R * R) ** 2 + (R / QF) ** 2)
PHI = math.atan2(R / QF, 1 - R * R)
assert round(R, 5) == 0.90499 and round(X, 2) == 3.91 and abs(PHI - math.pi / 4) < 1e-12

ALT = ("Two graphs one above the other against the same time from 0 to 40 milliseconds on a grid of 2.5 "
       "milliseconds. The upper one is the force in newtons, a cosine between plus and minus 2 with peaks at 0, 20 "
       "and 40 milliseconds. The lower one is the position in millimetres, a cosine between about plus and minus 4 "
       "whose peaks come one grid step later, at 2.5 and 22.5 milliseconds.")


@figure("f3-13-exr-lag", size=(WIDE, 2.6), alt=ALT)
def exr_lag(c):
    xs = [2.5 * k for k in range(17)]
    labels = [f"{x:g}" if k % 4 == 0 else "" for k, x in enumerate(xs)]
    top = ph.Frame(c, (0, 40), (-2.5, 2.5), box=(0, 1.45, 3.3, 2.45))
    top.axes("t", "F", "", "N", xticks=xs, xticklabels=[""] * len(xs), yticks=[-2, -1, 0, 1, 2],
             yticklabels=["-2", "", "0", "", "2"])
    top.curve(lambda t: 2 * math.cos(W * t * 1e-3), 0, 40, color="muted", n=800)
    bot = ph.Frame(c, (0, 40), (-5, 5), box=(0, 0, 3.3, 1.0))
    bot.axes("t", "x", "ms", "mm", xticks=xs, xticklabels=labels, yticks=[-4, -2, 0, 2, 4],
             yticklabels=["-4", "", "0", "", "4"])
    bot.curve(lambda t: X * math.cos(W * t * 1e-3 - PHI), 0, 40, color="accent", n=800, width=style.CURVE)
