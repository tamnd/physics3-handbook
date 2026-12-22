"""E3, Chapter 1, fig:lit-lab-record. Simulated readings of the torch lab, not a measurement.

The readings of _e3_01 (made from the model I_v = 28.0 cd, r0 = 9 mm, E_b = 0.8 lx with a random error of 2 percent of
the signal plus 0.2 lx, seed 7), with the background subtracted. (a) E - E_b against r on logarithmic scales, with
error bars; the solid line is I_v/(r + r0)^2 with the fitted I_v = 27.8 cd and r0 = 8.3 mm, and the dashed line is the
best power law with no r0, exponent -1.97 (asserted in _e3_01). (b) y = 1/sqrt(E - E_b) against r with error bars and
the weighted straight-line fit (slope 0.18975, intercept 0.00158), drawn from r = 0. (c) The ratio of the reading at
theta to the reading at 0, both less E_b, against theta, with cos(theta) dashed.
"""

import math

import numpy as np

from _e3_01 import ES_LAB, R_LAB, RATIO_LAB, SE_LAB, SY_LAB, TH_LAB, Y_LAB, _lab_checks
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FIT, IV, R0 = _lab_checks()
PL = np.polyfit(np.log(R_LAB), np.log(ES_LAB), 1)

ALT = ("Three graphs of simulated readings. (a) The illuminance less the background against the distance, both on "
       "logarithmic scales, from 0.15 to 2 metres and from 10 to 1000 lux. Ten points with small error bars fall "
       "along a straight line from 640 lux at 0.2 metres to 12 lux at 1.5 metres. A solid line through them is the "
       "model with the fitted values; a dashed power law lies almost on it. (b) The inverse square root of the "
       "illuminance against the distance from 0 to 1.6 metres: ten points on a straight line from the origin to 0.29 "
       "at 1.5 metres. (c) The ratio of the reading at an angle to the reading at zero against the angle, from 0 to "
       "90 degrees: six points that follow a dashed cosine curve up to 30 degrees and fall below it after.")


@figure("e3-01-lab-record", size=(FULL - 0.1, 2.1), panels=3, share=False, alt=ALT)
def lab_record(a, b, c):
    f = ph.Frame(a, (math.log10(0.15), math.log10(2.0)), (1.0, 3.0), box=(0.0, 0.0, 3.6, 2.6))
    xt = [0.2, 0.5, 1.0, 2.0]
    f.axes("r", r"E_\mathrm{v} - E_\mathrm{b}", "m", "lx", xticks=[math.log10(v) for v in xt],
           xticklabels=["0.2", "0.5", "1", "2"], yticks=[1, 2, 3], yticklabels=["10", "100", "1000"])
    rs = np.linspace(0.15, 1.7, 200)
    f.curve((np.log10(rs), np.log10(IV / (rs + R0) ** 2)))
    f.curve((np.log10(rs), (PL[1] + PL[0] * np.log(rs)) / math.log(10)), color="ink", width=style.VECTOR,
            dash="dashed")
    f.errorbars(np.log10(R_LAB), np.log10(ES_LAB), yerr=SE_LAB / (ES_LAB * math.log(10)))
    a.caption = "the readings"

    f = ph.Frame(b, (0.0, 1.6), (0.0, 0.32), box=(0.0, 0.0, 3.6, 2.6))
    f.axes("r", "y", "m", r"lx^{-1/2}", xticks=[0, 0.5, 1, 1.5], yticks=[0, 0.1, 0.2, 0.3])
    f.fit_line(FIT, 0.0, 1.6)
    f.errorbars(R_LAB, Y_LAB, yerr=SY_LAB)
    b.caption = "the straight line"

    f = ph.Frame(c, (0.0, 90.0), (0.0, 1.1), box=(0.0, 0.0, 3.6, 2.6))
    f.axes(r"\theta", r"\text{ratio}", "°", "", xticks=[0, 30, 60, 90], yticks=[0, 0.5, 1])
    ts = np.linspace(0.0, 90.0, 91)
    f.curve((ts, np.cos(np.radians(ts))), color="ink", width=style.VECTOR, dash="dashed")
    f.errorbars(TH_LAB, RATIO_LAB)
    c.caption = "the angle"
