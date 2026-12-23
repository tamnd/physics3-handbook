"""F4, Chapter 6, fig:pde-ground. A year of soil temperature at five depths at Lincoln 11 SW, Nebraska, in 2024.

The hourly data of data/F4/uscrn-soil (U.S. Climate Reference Network, 8778 hours), averaged over each UTC day: 366
daily means at 5, 10, 20, 50 and 100 cm (series1 to series5, with the dashes of SERIES_DASH), against the day of 2024.
The 5 cm daily means run from -0.275 C to 27.333 C and the 100 cm ones from 3.175 C to 22.45 C (asserted); the fitted
swings fall from 11.594 K to 8.963 K, and the fitted peak days rise from 205.63 to 220.31 (in _f4_06).
"""

import numpy as np
from _f4_06 import FITS, T_SOIL, V_SOIL

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DAY = np.floor(T_SOIL).astype(int)
DAYS = np.unique(DAY)
assert DAYS[0] == 0 and DAYS[-1] == 365 and DAYS.size == 366
MEAN = np.array([V_SOIL[DAY == d].mean(axis=0) for d in DAYS])
X = DAYS + 0.5
assert round(float(MEAN[:, 0].min()), 3) == -0.275 and round(float(MEAN[:, 0].max()), 3) == 27.333
assert round(float(MEAN[:, 4].min()), 3) == 3.175 and round(float(MEAN[:, 4].max()), 3) == 22.45
assert round(FITS[0][1] - FITS[4][1], 2) == 2.63 and round(FITS[4][2] - FITS[0][2], 1) == 14.7
NAMES = ["5", "10", "20", "50", "100"]
MONTHS = [0, 31, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335, 366]

ALT = ("A graph of the soil temperature in degrees Celsius against the day of 2024, from January to December, with "
       "five curves for the depths 5, 10, 20, 50 and 100 centimetres. All rise from a few degrees in winter to about "
       "25 degrees in late July and fall again. The 5 centimetre curve is the most ragged and swings the most, from "
       "just below 0 to about 27 degrees. The deeper curves are smoother, swing less and lag behind; the 100 "
       "centimetre curve stays between about 3 and 22 degrees and peaks in early August.")


@figure("f4-06-ground", size=(FULL, 2.2), alt=ALT)
def ground(c):
    f = ph.Frame(c, (0, 366), (-2, 30), box=(0, 0, 4.1, 1.9))
    f.axes("t", "T", "d", "°C", xticks=MONTHS[:-1] + [366], yticks=[0, 10, 20, 30], grid=False,
           xticklabels=["0", "", "60", "", "120", "", "180", "", "240", "", "300", "", "366"])
    c.path([f(0, 0), f(366, 0)], color="light", width=style.GRID)
    for k in range(5):
        f.curve((X, MEAN[:, k]), color=f"series{k + 1}", width=style.VECTOR if k else style.CURVE,
                dash=style.SERIES_DASH[k])
    for k, y in enumerate((26.0, 21.0, 16.0, 11.0, 6.0)):
        x = 392
        c.path([f(x - 14, y), f(x, y)], color=f"series{k + 1}", width=style.VECTOR, dash=style.SERIES_DASH[k])
        c.label(f(x, y), NAMES[k] + "\\,\\mathrm{cm}", pos="right", size="small", gap=2)
