"""F1, Chapter 4, fig:dan-exr-spring. The simulated periods of a body on a spring for five masses, on log-log axes,
with the line of the fit by least squares to the logarithms (slope 0.500).
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_04 import S_ICPT, S_SLOPE, SPRING

XR, YR = (0.04, 0.7), (0.25, 1.5)


def line(m):
    return 10**S_ICPT * m**S_SLOPE


ALT = ("A graph on log axes of the period in seconds, from 0.25 to 1.5 up, against the mass in kilograms, from 0.04 "
       "to 0.7 across. Five dots at 0.05, 0.1, 0.2, 0.3 and 0.5 kilograms lie on a straight line in the accent "
       "marked fit, which rises from near 0.3 seconds to near 1 second. The words simulated readings are at the "
       "lower right.")


@figure("f1-04-exr-spring", size=(WIDE, 2.6), alt=ALT)
def exr_spring(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    f.axes(xlabel="m (kg)", ylabel="T (s)", xticks=[0.05, 0.1, 0.2, 0.5], yticks=[0.3, 0.5, 1],
           xticklabels=["0.05", "0.1", "0.2", "0.5"], yticklabels=["0.3", "0.5", "1"])
    c.path([f(0.045, line(0.045)), f(0.65, line(0.65))], color="accent", width=1.0)
    for m, t in SPRING:
        f.mark(m, t, color="ink", r=2.0)
    c.text(f(0.3, line(0.3)), "fit", pos="above left", gap=6, color="accent")
    c.text(f(0.7, 0.25), "simulated readings", pos="above left", gap=4, color="mutedtext")
