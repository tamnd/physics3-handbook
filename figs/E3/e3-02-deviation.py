"""E3, Chapter 2, fig:rfr-deviation (eq:rfr-deviation, eq:rfr-prism-index). The deviation of a glass prism, A = 60
degrees and n = 1.52, against the angle of incidence. Below theta_1 = 29.4 degrees the ray does not leave by the
second face; the least deviation is 38.9 degrees at theta_1 = 49.5 degrees (asserted in _e3_02).
"""

import numpy as np

from _e3_02 import D_MIN, T1_EXIT, T1_MIN, W, deviation
from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the deviation of a prism, from 35 to 60 degrees, against the angle of incidence, from 20 to 90 "
       "degrees. The region below 29.4 degrees is shaded and marked no exit. The curve starts at about 59 degrees at "
       "29.4 degrees, falls to a flat lowest point of 38.9 degrees at 49.5 degrees, and rises again to about 59 "
       "degrees at 90 degrees. Dashed lines mark the lowest point on the two axes.")


@figure("e3-02-deviation", size=(W(0.75), 2.4), alt=ALT)
def dev_curve(c):
    f = ph.Frame(c, (20, 90), (35, 60), box=(0.0, 0.0, 7.0, 3.0))
    c.region([f(20, 35), f(T1_EXIT, 35), f(T1_EXIT, 60), f(20, 60)], color="muted", k=0.85)
    f.axes(r"\theta_1", r"\delta", r"^\circ", r"^\circ", xticks=[20, 30, 40, 50, 60, 70, 80, 90],
           yticks=[35, 40, 45, 50, 55, 60])
    xs = np.linspace(T1_EXIT + 1e-6, 90, 401)
    f.curve((xs, [deviation(x) for x in xs]))
    f.curve(([T1_MIN, T1_MIN], [35, D_MIN]), color="ink", width=style.CTRL, dash="dashed")
    f.curve(([20, T1_MIN], [D_MIN, D_MIN]), color="ink", width=style.CTRL, dash="dashed")
    f.point(T1_MIN, D_MIN, r=2.4)
    c.text(f(T1_MIN + 1.5, D_MIN), "least deviation", pos="below right")
    c.text(f((20 + T1_EXIT) / 2, 47.6), "no", pos="center")
    c.text(f((20 + T1_EXIT) / 2, 45.4), "exit", pos="center")
