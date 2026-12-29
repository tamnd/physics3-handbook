"""B2, Chapter 4, fig:pwp-lab-temp, Section 6. The gross load and the efficiency of West Phoenix CC5B against the
temperature of the air at Phoenix airport, for the 131 hours at 250 MW or more with a weather report
(data/B2/campd-arizona, refs/epa2026campd, refs/iem2026asos), January and June in two colours, with the lines of
the text: P = 259.2 MW - 0.200 MW/K x T and eta = 0.4672 - 1.6e-4 /K x T."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04lab import CC, ETA_T, P_T, TOP  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two scatter plots, one above the other, against the temperature of the air from 0 to 45 degrees Celsius. "
       "Top: the gross load, from 248 to 268 megawatts. The January dots lie between 3 and 22 degrees, most near "
       "256 to 259 megawatts, with one at 266; the June dots lie between 26 and 39 degrees, most near 250 to 255. A straight line "
       "falls gently from 259 at 0 degrees to 250 at 45. Bottom: the efficiency, from 0.45 to 0.48, with a line "
       "that falls from 0.467 to 0.460.")


@figure("b2-04-lab-temp", size=(4.8, 3.6), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def lab_temp(a, b):
    T, P, E, june = CC["T"][TOP], CC["P"][TOP], CC["eta"][TOP], CC["june"][TOP]
    for c, ys, fit, y0, y1, yt, y, unit in ((a, P, P_T, 248, 268, [250, 255, 260, 265], "P", "MW"),
                                            (b, E, ETA_T, 0.45, 0.48, [0.45, 0.46, 0.47, 0.48], r"\eta", "")):
        ph.plot_frame(c, 0, 45, y0, y1, x="T", xunit="°C", y=y, yunit=unit, xticks=[0, 10, 20, 30, 40],
                      yticks=yt, grid=False)
        for t, v, j in zip(T, ys, june):
            c.point((t, v), r=1.0, color="series2" if j else "series1")
        c.curve([(0, fit[1]), (45, fit[1] + 45 * fit[0])], color="ink", width=style.CURVE)
    a.text((12, 264), "January", pos="center")
    a.text((32, 260), "June", pos="center")
