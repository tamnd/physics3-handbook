"""E3, Chapter 2, fig:rfr-lab-record (lab:rfr-water-tank). Simulated readings of the water tank lab, not a measurement:
the angles of refraction were computed from Snell's law with n = 1.3313 (water relative to air at 650 nm), given a
random error of 0.3 degrees and rounded to 0.5 degrees.

The readings: theta_1 = 10, 20, ..., 80 degrees and theta_2 = 7.5, 15.0, 22.0, 29.0, 35.0, 40.5, 44.5, 48.0 degrees.
The straight line through the origin that fits best has the slope m = sum(s1 s2)/sum(s1^2) = 0.7506, with a standard
error of 0.0013 from the scatter, so n = 1/m = 1.3323 +- 0.0023, and arcsin(m) = 48.6 degrees (all asserted).
(a) sin(theta_2) against sin(theta_1) with the line y = m x. (b) The residuals s2 - m s1 against s1, from -0.0044 to
0.0039, with the zero line.
"""

import math

import numpy as np

from _e3_02 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

TH1 = np.array([10, 20, 30, 40, 50, 60, 70, 80], float)
TH2 = np.array([7.5, 15.0, 22.0, 29.0, 35.0, 40.5, 44.5, 48.0])
S1, S2 = np.sin(np.radians(TH1)), np.sin(np.radians(TH2))
M = float((S1 * S2).sum() / (S1 ** 2).sum())
RES = S2 - M * S1
SE = math.sqrt(float((RES ** 2).sum()) / (len(S1) - 1) / float((S1 ** 2).sum()))
assert [round(float(v), 4) for v in S1] == [0.1736, 0.3420, 0.5000, 0.6428, 0.7660, 0.8660, 0.9397, 0.9848]
assert [round(float(v), 4) for v in S2] == [0.1305, 0.2588, 0.3746, 0.4848, 0.5736, 0.6494, 0.7009, 0.7431]
assert round(M, 4) == 0.7506 and round(1 / M, 4) == 1.3323
assert round(SE, 4) == 0.0013 and round(SE / M ** 2, 4) == 0.0023
assert round(math.degrees(math.asin(M)), 1) == 48.6
assert [round(float(v), 4) for v in RES] == [0.0002, 0.0021, -0.0007, 0.0023, -0.0014, -0.0006, -0.0044, 0.0039]

ALT = ("Two graphs of simulated readings. (a) The sine of the angle of refraction, from 0 to 0.8, against the sine of "
       "the angle of incidence, from 0 to 1. Eight points lie on a straight line from the origin to about 0.74 at "
       "0.98; the line is the best fit through the origin, and its slope is 1 over n. (b) The residuals, the "
       "distance of each point from the line, from minus 0.005 to plus 0.005, against the sine of the angle of "
       "incidence. The eight points scatter above and below the zero line, by less than 0.005, with no trend.")

BOX = (0.0, 0.0, 3.4, 2.4)


@figure("e3-02-lab-record", size=(W(1.0), 2.3), panels=2, share=False, alt=ALT)
def lab_record(a, b):
    f = ph.Frame(a, (0.0, 1.0), (0.0, 0.8), box=BOX)
    f.axes(r"\sin\theta_1", r"\sin\theta_2", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[0, 0.2, 0.4, 0.6, 0.8])
    f.curve(([0.0, 1.0], [0.0, M]))
    for x, y in zip(S1, S2, strict=True):
        f.point(x, y, r=2.2)
    a.text(f(0.45, M * 0.45), "slope $1/n$", pos="below right")
    a.caption = "sines and the fitted line"

    f = ph.Frame(b, (0.0, 1.0), (-0.006, 0.006), box=BOX)
    f.axes(r"\sin\theta_1", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[-0.005, 0, 0.005])
    f.curve(([0.0, 1.0], [0.0, 0.0]), color="ink", width=style.CTRL, dash="dashed")
    for x, r in zip(S1, RES, strict=True):
        b.segment(f(x, 0.0), f(x, r), color="muted", width=style.CONSTR)
        f.point(x, r, r=2.2)
    b.text(f(0.0, 0.006) + (0.0, 0.25), "residual", pos="right")
    b.caption = "residuals"
