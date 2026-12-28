"""E2, Chapter 1, fig:ckt-mean-rms. A square wave from 0 V to 5.0 V, on half the time: its mean and its rms.

On DC volts a meter reads the mean, 2.5 V (dashed). The rms of the whole wave is sqrt(5.0^2/2) = 3.54 V (dotted):
it sets the power in a resistor. The changing part, the wave less its mean, goes from -2.5 V to +2.5 V, so its rms,
which a true-rms meter on AC volts reads, is 2.5 V; the squares add, 2.5^2 + 2.5^2 = 3.54^2. A meter that takes the
mean size of the changing part and multiplies it by 1.11, the ratio for a sine wave, reads 2.78 V.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HIGH = 5.0
MEAN = HIGH / 2
RMS = math.sqrt(HIGH ** 2 / 2)
AC_RMS = HIGH / 2
assert abs(RMS - 3.5355) < 1e-4 and abs(MEAN ** 2 + AC_RMS ** 2 - RMS ** 2) < 1e-12
assert abs(round(1.11 * AC_RMS, 2) - 2.78) < 1e-9

ALT = ("A graph of voltage against time over three periods. The wave jumps between 0 and 5.0 volts, spending half "
       "of each period at each. A dashed level line at 2.5 volts is the mean, which a meter reads on DC volts. A "
       "dotted level line at 3.54 volts is the rms of the whole wave.")


@figure("e2-01-mean-rms", size=(WIDE, 2.2), alt=ALT)
def mean_rms(c):
    f = ph.Frame(c, (0, 3.4), (0, 6), box=(0, 0, 3.2, 1.8))
    f.axes("t", "V", "", "V", xticks=[], yticks=[0, 2.5, 5], yticklabels=["0", "2.5", "5.0"])
    xs, ys = [0.0], [HIGH]
    for k in range(3):
        xs += [k + 0.5, k + 0.5, k + 1.0, k + 1.0]
        ys += [HIGH, 0.0, 0.0, HIGH]
    xs, ys = xs[:-1], ys[:-1]
    f.curve((xs, ys))
    f.curve(([0, 3.0], [MEAN, MEAN]), color="ink", width=style.CTRL, dash="dashed")
    f.curve(([0, 3.0], [RMS, RMS]), color="ink", width=style.CTRL, dash="dotted")
    c.text(f(3.0, MEAN), "mean 2.5 V", pos="right", size="footnotesize")
    c.text(f(3.0, RMS), "rms 3.54 V", pos="right", size="footnotesize")
