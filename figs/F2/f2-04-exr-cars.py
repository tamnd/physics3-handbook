"""F2, Chapter 4, fig:dis-exr-cars (exr:dis-cars). The numbers of cars a student counts in 20 intervals of one
minute near a traffic light, as bars against the number of the interval. The counts are simulated, as the exercise
and the caption say. The asserts check the numbers of the solution: the mean 6.0, s^2 = 22.1 and their ratio 3.68.
"""

import numpy as np

from _f2_04 import hbar

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

CARS = [2, 11, 3, 0, 12, 9, 1, 4, 13, 2, 8, 10, 3, 1, 14, 6, 2, 9, 0, 10]
_c = np.array(CARS, float)
assert sum(CARS) == 120 and round(float(_c.mean()), 1) == 6.0 and round(float(_c.var(ddof=1)), 1) == 22.1
assert round(float(_c.var(ddof=1) / _c.mean()), 2) == 3.68

ALT = ("Simulated data. Twenty bars of the number of cars against the interval from 1 to 20, with heights "
       "2, 11, 3, 0, 12, 9, 1, 4, 13, 2, 8, 10, 3, 1, 14, 6, 2, 9, 0 and 10.")


@figure("f2-04-exr-cars", size=(WIDE, 2.0), alt=ALT)
def exr_cars(c):
    f = ph.Frame(c, (0.3, 20.7), (0, 15), box=(0, 0, 3.6, 1.7))
    f.axes(r"\text{interval}", r"\text{cars}", "", "", xticks=(1, 5, 10, 15, 20), yticks=(0, 5, 10, 15),
           grid=False, over=0.1)
    for j, n in enumerate(CARS, start=1):
        if n:
            hbar(c, f, j - 0.35, j + 0.35, n, color="accent")
