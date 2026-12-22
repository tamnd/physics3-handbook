"""F3, Chapter 13, fig:sod-exr-decay. A damped free decay to read, for exr:sod-decay-record.

x = 50 mm exp(-gamma t)(cos(omega_d t) + (gamma/omega_d) sin(omega_d t)) with T_d = 0.80 s and gamma = 0.350 1/s,
lifted to 50 mm and let go at rest, from 0 to 6 s (accent), on a grid of 0.4 s and 10 mm. Its peaks are at t = n T_d
with the heights 50 exp(-0.28 n) mm: 50 at 0 s and 12.3 at 4.0 s (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TD, G = 0.80, 0.350
WD = 2 * math.pi / TD


def pos(t: float) -> float:
    return 50 * math.exp(-G * t) * (math.cos(WD * t) + G / WD * math.sin(WD * t))


assert round(pos(0.0), 6) == 50.0 and round(pos(5 * TD), 1) == 12.3
assert abs(pos(4.0 + 1e-6) - pos(4.0 - 1e-6)) < 1e-9

ALT = ("A graph of the position in millimetres against the time from 0 to 6 seconds on a fine grid. The curve "
       "starts at a peak of 50 millimetres and swings about zero with a period of 0.8 seconds, each peak lower "
       "than the one before; the sixth peak, at 4 seconds, is about 12 millimetres high.")


@figure("f3-13-exr-decay", size=(WIDE, 2.2), alt=ALT)
def exr_decay(c):
    f = ph.Frame(c, (0, 6), (-50, 55), box=(0, 0, 3.3, 1.75))
    xs = [round(0.4 * k, 1) for k in range(16)]
    f.axes("t", "x", "s", "mm", xticks=xs, xticklabels=[f"{x:g}" if k % 3 == 0 else "" for k, x in enumerate(xs)],
           yticks=list(range(-50, 51, 10)),
           yticklabels=[f"{y}" if y % 50 == 0 or y == 0 else "" for y in range(-50, 51, 10)])
    f.curve(pos, 0, 6, color="accent", n=1500, width=style.CURVE)
