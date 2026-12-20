"""M2, Chapter 1, fig:sho-pendulum-amplitude. The period of a pendulum against its amplitude, and a large swing.

(a) T/T0 against the amplitude theta0 from 0 to 150 degrees: the exact value 1/agm(1, cos(theta0/2)), which equals
@eq:period-integral; the two-term series @eq:sho-pendulum-correction; and the small-angle value 1. A dashed line marks
60 degrees, the amplitude of ex:sho-pendulum-60 and of panel (b). (b) The angle of a pendulum let go from rest at 60
degrees, integrated from @eq:sho-pendulum with the classical Runge-Kutta method, against 60 cos(2 pi t/T0).
"""

import math

import numpy as np
from _m2_01 import DASH, pendulum_rk4, period_factor, series_factor

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A graph of the period divided by the small-angle period against the amplitude, from 0 to 150 degrees. A "
       "flat line at 1 is labelled small angle. The exact curve starts at 1 and rises slowly, then faster, to about "
       "1.76 "
       "at 150 degrees. The series curve follows the exact curve up to about 60 degrees, which a dashed line marks, "
       "and then falls below it. (b) A graph of the angle in degrees against time in units of the small-angle period, "
       "from 0 to 2.2. The pendulum let go from 60 degrees and a cosine of the same amplitude start together at 60 "
       "degrees. The pendulum falls behind, and after two periods it is visibly late.")

T1 = 2.2
TS, THS = pendulum_rk4(math.radians(60), T1, n=4400)
# The computed swing takes 1.0732 small-angle periods, as ex:sho-pendulum-60 says: the angle crosses zero first at
# a quarter of that.
_k = int(np.argmax(THS < 0))
assert abs(TS[_k] - period_factor(math.radians(60)) / 4) < 1e-3


@figure("m2-01-pendulum-amplitude", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def amplitude(a, b):
    f = ph.Frame(a, (0, 150), (1.0, 1.8), box=(0, 0, 4.0, 2.4))
    f.axes("\\theta_0", "T/T_0", xunit="^\\circ", xticks=[0, 30, 60, 90, 120, 150], yticks=[1.0, 1.2, 1.4, 1.6, 1.8],
           yticklabels=["1", "1.2", "1.4", "1.6", "1.8"])
    f.curve(lambda d: 1.0, 0, 150, color="muted", width=style.VECTOR)
    f.curve(lambda d: period_factor(math.radians(d)), 0, 150, color="series1")
    f.curve(lambda d: series_factor(math.radians(d)), 0, 150, color="series2", dash=DASH["series2"])
    a.segment(f(60, 1.0), f(60, 1.8), color="muted", width=style.CONSTR, dash="dashed")
    a.text(f(150, period_factor(math.radians(150))), "exact", pos="right", color="series1", gap=3)
    a.text(f(150, series_factor(math.radians(150))), "series", pos="right", color="series2", gap=3)
    a.text(f(150, 1.0), "small angle", pos="above left", color="muted", gap=3)
    a.caption = "the period"

    g = ph.Frame(b, (0, T1), (-70, 70), box=(0, 0, 4.0, 2.4))
    g.axes("t/T_0", "\\theta", yunit="^\\circ", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-60, -30, 0, 30, 60],
           xticklabels=["0", "0.5", "1", "1.5", "2"])
    g.curve(lambda t: 60 * math.cos(2 * math.pi * t), 0, T1, color="series2", width=style.VECTOR,
            dash=DASH["series2"])
    g.curve((TS, np.degrees(THS)), color="series1")
    b.text(g(T1, 60 * math.cos(2 * math.pi * T1)), "cosine", pos="right", color="series2", gap=3)
    b.text(g(T1, math.degrees(THS[-1])), "pendulum", pos="right", color="series1", gap=3)
    b.caption = "a swing from $60^\\circ$"
