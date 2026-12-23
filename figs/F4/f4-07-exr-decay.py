"""F4, Chapter 7, fig:sep-exr-decay (exr:sep-decay-plot). The middle of a steel rod hot in the middle, on a log scale.

A steel rod 10 cm long, D = 4.0e-6 m^2/s, both ends in ice water, starts as a tent 40 K high: tau1 = L^2/(pi^2 D) =
253.30 s. The middle T_mid = sum over odd n of 8 u0/(n^2 pi^2) exp(-n^2 t/tau1) from 1000 terms, read every minute and
rounded to 0.1 K: 40.0, 26.0, 20.2, ..., 0.9 K at 15 min (asserted). The line is the least-squares fit of ln T to the
points from 5 min on: tau1 = 252.99 s and the intercept 32.47 K, against 8 u0/pi^2 = 32.423 K (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, D, U0 = 0.10, 4.0e-6, 40.0
TAU = L * L / (math.pi ** 2 * D)
assert round(TAU, 2) == 253.30


def mid(t):
    return sum(8 * U0 / (n * n * math.pi ** 2) * math.exp(-n * n * t / TAU) for n in range(1, 2001, 2))


TM = np.arange(0, 16)
READ = np.array([round(mid(60.0 * m), 1) for m in TM])
assert list(READ[:4]) == [40.0, 26.0, 20.2, 15.9] and READ[-1] == 0.9
LATE = TM >= 5
SLOPE, ICPT = np.polyfit(60.0 * TM[LATE], np.log(READ[LATE]), 1)
assert round(-1 / SLOPE, 2) == 252.99 and round(math.exp(ICPT), 2) == 32.47
assert round(8 * U0 / math.pi ** 2, 3) == 32.423
YT = [1, 2, 5, 10, 20, 50]

ALT = ("The temperature at the middle of a steel rod, in kelvin above the ice water, on a logarithmic scale from 0.5 "
       "to 50 against the time from 0 to 15 minutes. Sixteen dots, one each minute, fall from 40 at the start to 0.9 "
       "at 15 minutes. From 5 minutes on they lie on a straight falling line; the first few dots lie above it, and "
       "the line meets the axis at about 32.")


@figure("f4-07-exr-decay", size=(WIDE, 2.0), alt=ALT)
def exr_decay(c):
    f = ph.Frame(c, (0, 15.5), (math.log(0.5), math.log(55)), box=(0, 0, 3.2, 1.6))
    f.axes("t", "T_\\mathrm{mid}", "min", "K", xticks=[0, 5, 10, 15], yticks=[math.log(v) for v in YT],
           yticklabels=[str(v) for v in YT], grid=False)
    tl = np.array([0.0, 15.5])
    f.curve((tl, ICPT + SLOPE * 60 * tl), color="accent", width=style.VECTOR)
    for m, v in zip(TM, READ):
        f.point(float(m), math.log(v), r=2.0)
