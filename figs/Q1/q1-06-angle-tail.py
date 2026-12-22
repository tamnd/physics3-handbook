"""Q1, Chapter 6, fig:rth-angle-tail. The share of alpha particles turned through more than theta by many small
pushes, the Rayleigh law eq:rth-rayleigh, as log10 P = -(theta/theta_0)^2 / ln 10, with the width that Geiger
measured for gold: a most likely angle of 0.87 degrees, theta_0 = sqrt(2) 0.87 degrees."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A plot of the base-ten logarithm of the share of alpha particles turned through more than theta, from 0 "
       "down to minus 30, against theta in degrees from 0 to 10. A curve starts at 0 on the left and falls ever "
       "faster, like a downward parabola: through about minus 2.6 at 3 degrees and minus 7.2 at 5 degrees, "
       "both marked by dots, to minus 28.7 at 10 degrees. A text at the lower left says that at 90 degrees the "
       "value is minus 2324.")

TH0 = math.sqrt(2) * 0.87


def lg(t: float) -> float:
    return -(t / TH0) ** 2 / math.log(10)


assert [f"{lg(t):.1f}" for t in (3, 5, 10)] == ["-2.6", "-7.2", "-28.7"] and f"{lg(90):.0f}" == "-2324"


@figure("q1-06-angle-tail", size=(FULL, 2.6), alt=ALT)
def angle_tail(c):
    g = ph.Frame(c, (0, 10), (-30, 0), box=(0, 0, 6.4, 3.0))
    g.axes(r"\theta\;(^\circ)", r"\log_{10} P(>\theta)", xticks=range(0, 11), yticks=[-30, -25, -20, -15, -10, -5, 0],
           xat=-30)
    g.curve(lg, 0, 10, n=200)
    for t in (3, 5):
        g.point(t, lg(t), r=1.8)
    c.text(g(0.4, -26), r"at $90^\circ$ the value is $-2324$", pos="right")
