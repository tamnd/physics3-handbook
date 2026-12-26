"""A1, Chapter 13, fig:exo-pulsar. How early or late the pulses of PSR B1257+12 arrive over three years, from the
orbits of the planets B and C.

The delay by pulsar_delay of _a1_13.py: the Keplerian elements of konacki2003, Table 2 (x = 1.3106 and 1.4134 ms,
e = 0.0186 and 0.0252, P = 66.5419 and 98.2114 d), summed over the two planets, from the epoch MJD 49750 for
1100 days. A positive delay means that the pulse comes late.

Numbers checked below: the delay stays within plus and minus 2.75 ms and reaches beyond plus and minus 2.6 ms; the
beat of the two periods, 1/(1/66.54 - 1/98.21) = 206 days.
"""

import math

import numpy as np
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_13 as s

T = np.linspace(0, 1100, 4401)
DELAY = s.pulsar_delay(s.PULSAR_EPOCH + T)
assert 2.6 < DELAY.max() < 2.75 and -2.75 < DELAY.min() < -2.6, (DELAY.min(), DELAY.max())
PB, PC = s.PULSAR[0][4], s.PULSAR[1][4]
assert round(1 / (1 / PB - 1 / PC)) == 206

ALT = ("A graph of the delay of the pulses of the pulsar PSR B1257+12, from minus 3 to 3 milliseconds, against "
       "time from 0 to 1100 days. The curve swings up and down with a period of about 66 days, but the height of "
       "its swings grows and shrinks, from under 1 to about 2.7 milliseconds, in a pattern that repeats about every "
       "200 days.")


@figure("a1-13-pulsar", size=(FULL, 2.2), aspect="auto", alt=ALT)
def pulsar(c):
    f = ph.Frame(c, (0.0, 1100.0), (-3.2, 3.2), box=(0, 0, 10.0, 3.2))
    f.axes("t", r"\Delta t", "d", "ms", xticks=[0, 200, 400, 600, 800, 1000], yticks=[-3, -2, -1, 0, 1, 2, 3],
           grid=True)
    f.curve((T, DELAY), color="accent", width=1.0)
