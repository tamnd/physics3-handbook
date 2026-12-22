"""F3, Chapter 13, fig:sod-exr-ring. The ring of an RLC circuit to read, for exr:sod-ring-trace.

v = 2.0 V exp(-gamma t)(cos(omega_d t) + (gamma/omega_d) sin(omega_d t)) with T_d = 0.30 ms and gamma = ln 2/0.90 ms
= 770.2 1/s, from 0 to 2.1 ms (accent), on a grid of 0.1 ms and 0.5 V. The peaks at 0, 0.90 and 1.80 ms are 2.0,
1.0 and 0.5 V (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TD = 0.30e-3
G = math.log(2) / 0.90e-3
WD = 2 * math.pi / TD


def volt(t_ms: float) -> float:
    t = t_ms * 1e-3
    return 2.0 * math.exp(-G * t) * (math.cos(WD * t) + G / WD * math.sin(WD * t))


assert round(G, 1) == 770.2
assert [round(volt(t), 6) for t in (0.0, 0.9, 1.8)] == [2.0, 1.0, 0.5]

ALT = ("A graph of the voltage in volts against the time from 0 to 2.1 milliseconds on a fine grid. The curve starts "
       "at a peak of 2 volts and swings about zero, seven full swings in all, each peak lower than the one before: "
       "about 1 volt at 0.9 milliseconds and 0.5 volts at 1.8 milliseconds.")


@figure("f3-13-exr-ring", size=(WIDE, 2.2), alt=ALT)
def exr_ring(c):
    f = ph.Frame(c, (0, 2.1), (-2.0, 2.2), box=(0, 0, 3.3, 1.75))
    xs = [round(0.1 * k, 1) for k in range(22)]
    f.axes("t", "v", "ms", "V", xticks=xs, xticklabels=[f"{x:g}" if k % 3 == 0 else "" for k, x in enumerate(xs)],
           yticks=[-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], yticklabels=["-2", "", "-1", "", "0", "", "1", "", "2"])
    f.curve(volt, 0, 2.1, color="accent", n=1500, width=style.CURVE)
