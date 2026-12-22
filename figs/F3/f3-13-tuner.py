"""F3, Chapter 13, fig:sod-tuner. A tuned circuit with Q = 50 against stations every 10 kHz.

The power taken from a drive of equal strength at each frequency, over its peak: 1/(1 + Q^2 (f/f0 - f0/f)^2) with
Q = 50 and f0 = 1/(2 pi sqrt(L C)), L = 0.25 mH: C = 101.321 pF gives f0 = 1000.0 kHz (solid, accent) and C = 99.32
pF gives f0 = 1010.0 kHz (dashed, accent), for f from 955 to 1045 kHz. Thin muted vertical lines mark the stations
from 960 to 1040 kHz.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, Q = 0.25e-3, 50.0
CS = [(101.321e-12, "solid"), (99.32e-12, "dashed")]


def f0(c: float) -> float:
    return 1 / (2 * math.pi * math.sqrt(L * c)) / 1e3


def power(c: float):
    g = f0(c)
    return lambda f: 1 / (1 + Q * Q * (f / g - g / f) ** 2)


assert [round(f0(c), 1) for c, _ in CS] == [1000.0, 1010.0]
assert round(power(CS[0][0])(1010.0), 2) == 0.50 and power(CS[0][0])(1030.0) < 0.11

ALT = ("Two peaked curves of the power in units of the peak against the frequency from 955 to 1045 kilohertz, with "
       "thin vertical lines at the stations every 10 kilohertz from 960 to 1040. A solid curve peaks at 1000 and is "
       "near one half at the neighbouring stations, 990 and 1010. A dashed curve of the same shape peaks at 1010.")


@figure("f3-13-tuner", size=(FULL, 1.9), alt=ALT)
def tuner(c):
    f = ph.Frame(c, (955, 1045), (0, 1.1), box=(0, 0, 4.4, 1.4))
    f.axes("f", "P/P_\\mathrm{max}", "kHz", "", xticks=list(range(960, 1041, 10)), yticks=[0, 0.5, 1], grid=False)
    for s in range(960, 1041, 10):
        c.segment(f(s, 0), f(s, 1.05), color="muted", width=style.CONSTR)
    for cap, d in CS:
        f.curve(power(cap), 955, 1045, color="accent", dash=d, n=900)
