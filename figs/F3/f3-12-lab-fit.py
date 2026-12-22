"""F3, Chapter 12, fig:fod-lab-fit. The log plot of the simulated readings of lab:fod-cooling-mug.

The readings LAB_READINGS of _f3_12, one each minute from 0 to 40 min, are simulated readings of an open mug in a room
at LAB_TA = 21.4 C (from the model of sec:fod-limits with noise, not a measurement). (a) ln(T - 21.4), with T in C,
against the time (ink dots), with the least-squares line through the first 10 minutes, 0 to 10 min (accent, dashed,
time constant 23.13 min), and the line through the last 20, 20 to 40 min (accent, solid, 29.71 min), each drawn over
the whole run, so that the early line ends below the late dots and the late line starts below the early dots. (b) The
residuals of one line through all 41 readings (time constant 27.55 min): they bow, above the line at both ends and
below it in the middle, from +0.055 at 0 min to -0.023 near 17 min.
"""

import numpy as np
from _f3_12 import LAB_READINGS, LAB_TA, fit_log

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.arange(41)
Y = np.log(np.array(LAB_READINGS) - LAB_TA)
A1, B1, _, _ = fit_log(range(0, 11))
A2, B2, _, _ = fit_log(range(20, 41))
A0, B0, _, _ = fit_log(range(41))
RES = Y - A0 - B0 * T
assert round(-1 / B1, 2) == 23.13 and round(-1 / B2, 2) == 29.71 and round(-1 / B0, 2) == 27.55
assert round(float(RES[0]), 3) == 0.055 and round(float(RES.min()), 3) == -0.023
assert round(A1 + 40 * B1, 1) == 2.3 and round(A2, 1) == 3.9

ALT = ("(a) Dots of the logarithm of the excess of the mug over the room against the time, one each minute from 0"
       " to 40 minutes, falling from about 4.0 to about 2.6. A steeper dashed straight line fits the first 10 "
       "minutes and, drawn on to 40 minutes, ends at about 2.3, below the late dots. A less steep solid straight "
       "line fits the minutes from 20 to 40 and, drawn back to the start, begins at about 3.9, below the early "
       "dots. (b) The residuals of one straight line through all 41 dots, from minus 0.03 to plus 0.06: they lie "
       "above zero at both ends and below it in the middle, a bow.")


@figure("f3-12-lab-fit", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (0, 40), (2.2, 4.2), box=(0, 0, 2.3, 1.7))
    f.axes("t", "\\ln(T - T_\\mathrm{a})", "min", "", xticks=[0, 10, 20, 30, 40], yticks=[2.5, 3, 3.5, 4],
           grid=False, xat=2.2)
    f.curve(lambda t: A1 + B1 * t, 0, 40, color="accent", dash="dashed")
    f.curve(lambda t: A2 + B2 * t, 0, 40, color="accent")
    for t, y in zip(T, Y):
        f.point(float(t), float(y), r=1.3)
    a.caption = "the log plot"

    g = ph.Frame(b, (0, 40), (-0.04, 0.07), box=(0, 0, 2.3, 1.7))
    g.axes("t", "r", "min", "", xticks=[0, 10, 20, 30, 40], yticks=[-0.02, 0, 0.02, 0.04, 0.06], grid=False,
           xat=-0.04)
    b.segment(g(0, 0), g(40, 0), color="muted", width=style.CONSTR)
    for t, r in zip(T, RES):
        g.point(float(t), float(r), r=1.3)
    b.caption = "residuals of one line"
