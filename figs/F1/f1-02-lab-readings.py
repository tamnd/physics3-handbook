"""F1, Chapter 2, fig:oom-lab-readings. The simulated readings of lab:oom-pinhole-sun: the diameter d of the image of
the Sun against the distance L from the pinhole to the card, the fit by least squares (slope 9.10 mm/m, intercept
1.0 mm) and the dashed line through zero with the slope of the true angle of the Sun, 9.30 mm/m.

The readings are simulated, not measured: they are those of the table of the lab.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_02 import LAB_D, LAB_L, P_FIT, THETA_FIT, THETA_TRUE

ALT = ("A graph of the diameter of the image in millimetres, from 0 to 20 up, against the distance from the pinhole "
       "to the card in metres, from 0 to 2.2 across. The words simulated readings are at the top left. Four dots at "
       "0.5, 1.0, 1.5 and 2.0 m lie at 5.5, 10.0, 15.0 and 19.0 mm. A solid line through them is marked fit, slope "
       "9.10 mm/m, and meets the axis of d at 1.0 mm. A dashed line from zero is marked true angle, 9.30 mm/m, and "
       "lies a little above the solid line at the right.")


@figure("f1-02-lab-readings", size=(WIDE, 2.6), alt=ALT)
def lab_readings(c):
    f = Frame(c, (0, 2.2), (0, 22), (0, 0, 3.3, 2.0))
    f.axes(xlabel="L (m)", ylabel="d (mm)", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 5, 10, 15, 20])
    c.path([f(0, P_FIT), f(2.15, P_FIT + THETA_FIT * 2.15)], color="accent", width=1.0)
    c.path([f(0, 0), f(2.15, THETA_TRUE * 2.15)], color="ink", width=0.7, dash="dashed")
    for x, y in zip(LAB_L, LAB_D):
        f.mark(x, y, color="ink", r=2.0)
    c.text(f(1.25, P_FIT + THETA_FIT * 1.25), "fit, slope 9.10 mm/m", pos="below right", gap=5, color="accent")
    c.text(f(0.9, THETA_TRUE * 0.9), "true angle, 9.30 mm/m", pos="above left", gap=5)
    c.text(f(0.05, 20.5), "simulated readings", pos="right")
