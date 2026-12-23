"""F4, Chapter 5, fig:lpl-repeated. The modes of a pole of order 1, 2 and 3 at s = -1.

The inverse transforms of 1/(s + 1), 1/(s + 1)^2 and 1/(s + 1)^3 are e^(-t), t e^(-t) and t^2 e^(-t)/2, drawn for
0 <= t <= 8 in ink with the dashes solid, dashed and dotted of style.SERIES_DASH. Their peaks are at t = 0, 1 and 2,
with the heights 1, 1/e = 0.3679 and 2/e^2 = 0.2707 (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 8, 801)
MODES = [np.exp(-T), T * np.exp(-T), T * T * np.exp(-T) / 2]
assert abs(MODES[1].max() - 1 / math.e) < 1e-9 and abs(MODES[2].max() - 2 / math.e ** 2) < 1e-9
NAMES = ["1/(s + 1)", "1/(s + 1)^2", "1/(s + 1)^3"]
AT = [(0.55, 0.62), (1.55, 0.40), (3.45, 0.30)]

ALT = ("A graph against time from 0 to 8 of three curves that all die away. A solid one starts at 1 and falls at "
       "once. A dashed one starts at 0, rises to a peak of about 0.37 at time 1 and falls. A dotted one starts flat at "
       "0, rises to a lower and later peak of about 0.27 at time 2, and falls more slowly.")


@figure("f4-05-repeated", size=(WIDE, 1.8), alt=ALT)
def repeated(c):
    f = ph.Frame(c, (0, 8), (0, 1.05), box=(0, 0, 3.4, 1.55))
    f.axes("t", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.5, 1], grid=False)
    for k in range(3):
        f.curve((T, MODES[k]), color="ink", width=style.CURVE, dash=style.SERIES_DASH[k])
        c.label(f(*AT[k]), NAMES[k], pos="right", size="small")
