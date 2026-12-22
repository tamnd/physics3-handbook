"""E3, Chapter 1, fig:lit-fizeau-curve. The light that comes back through Fizeau's wheel against its turning rate.

The model of _e3_01.fizeau: a narrow beam and teeth as wide as the gaps, N = 720 and L = 8633 m, with today's c. The
light is gone at f = c/(4 N L) = 12.06 turns per second, back at 24.12, gone again at 36.17 and 60.29 (asserted). A
real beam has a width, which rounds the corners. Fizeau saw the first dark at 12.6 turns per second (a dot); there the
model lets through 4.5 percent (asserted), too little to see against the glare of the plate.
"""

import numpy as np

from _e3_01 import F_DARK, fizeau
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

DARKS = [F_DARK * k for k in (1, 3, 5)]
assert [round(x, 2) for x in DARKS] == [12.06, 36.17, 60.29]
assert round(float(fizeau(12.6)), 3) == 0.045

ALT = ("A graph of the fraction of light that comes back through the wheel against the turning rate, from 0 to 70 "
       "turns per second. It is a zigzag: 1 at rest, falling in a straight line to 0 at 12.06, rising to 1 at 24.1, "
       "falling to 0 at 36.2, and again to 0 at 60.3. A dot marks Fizeau's 12.6 turns per second, close to the first "
       "zero.")


@figure("e3-01-fizeau-curve", size=(FULL * 0.8, 2.0), alt=ALT)
def curve(c):
    f = ph.Frame(c, (0.0, 70.0), (0.0, 1.1), box=(0.0, 0.0, 7.0, 3.0))
    f.axes("f", "T", r"s^{-1}", "", xticks=[0, 12.06, 24.12, 36.17, 48.23, 60.29],
           xticklabels=["0", "12.1", "24.1", "36.2", "48.2", "60.3"], yticks=[0, 0.5, 1])
    fs = np.linspace(0.0, 70.0, 1401)
    f.curve((fs, fizeau(fs)))
    f.point(12.6, float(fizeau(12.6)), r"12.6", pos="above right", color="ink")
