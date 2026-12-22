"""F3, Chapter 13, fig:sod-exr-curve. A measured power curve to read, for exr:sod-curve-read.

P = 12 mW/(1 + Q^2 (f/f0 - f0/f)^2) with f0 = 2.50 Hz and Q = 8, for f from 2.0 to 3.0 Hz (accent), on a grid of
0.05 Hz and 1 mW. It is half of its peak at 2.3486 and 2.6611 Hz, a width of f0/Q = 0.3125 Hz (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F0, Q, PMAX = 2.50, 8.0, 12.0


def power(f: float) -> float:
    return PMAX / (1 + Q * Q * (f / F0 - F0 / f) ** 2)


_lo = F0 * (-1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2
_hi = F0 * (1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2
assert (round(_lo, 4), round(_hi, 4)) == (2.3486, 2.6611) and abs(_hi - _lo - 0.3125) < 1e-12
assert abs(power(_lo) - 6.0) < 1e-12

ALT = ("A graph of the mean power in milliwatts against the drive frequency from 2.0 to 3.0 hertz on a fine grid. "
       "A single peak rises from about 1 milliwatt to 12 milliwatts at 2.5 hertz and falls again; it is at 6 "
       "milliwatts near 2.35 and 2.66 hertz.")


@figure("f3-13-exr-curve", size=(WIDE, 2.3), alt=ALT)
def exr_curve(c):
    f = ph.Frame(c, (2.0, 3.0), (0, 13), box=(0, 0, 3.3, 1.8))
    xs = [round(2.0 + 0.05 * k, 2) for k in range(21)]
    f.axes("f", "P", "Hz", "mW", xticks=xs, xticklabels=[f"{x:.1f}" if k % 2 == 0 else "" for k, x in enumerate(xs)],
           yticks=list(range(0, 14)), yticklabels=[f"{y}" if y % 2 == 0 else "" for y in range(0, 14)])
    f.curve(power, 2.0, 3.0, color="accent", n=800, width=style.CURVE)
