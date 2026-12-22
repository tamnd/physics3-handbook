"""E1, Chapter 6, fig:cur-rc-steps. The error of two step methods against the number of steps, from sims/E1/rc.

The error of V_C at t = 3 RC in the charge of fig:cur-rc-charge, for N = 5 to 320 steps in each time constant, on
logarithmic scales. Euler's method falls as 1/N (a slope of -1); the method of Runge and Kutta of the fourth order
falls as 1/N^4 (a slope of -4). From 160 to 320 steps the RK4 error falls by 2^4.01.
"""

import math
import os

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "rc", "out")
D = ph.read_table(os.path.join(OUT, "steps.csv"))
N = D["steps_per_tau"]
assert list(N) == [5, 10, 20, 40, 80, 160, 320]
ORDER = math.log2(D["error_rk4"][-2] / D["error_rk4"][-1])
assert abs(ORDER - 4.01) < 0.005 and abs(math.log2(D["error_euler"][-2] / D["error_euler"][-1]) - 1) < 0.01
assert abs(D["error_euler"][-1] - 1.2e-3) < 0.05e-3 and abs(D["error_rk4"][-1] - 5.9e-13) < 0.05e-13

ALT = ("A graph with logarithmic scales. Across: the number of steps in each time constant, 5, 10, 20, 40, 80, "
       "160 and 320. Up: the error of the computed voltage, from 10 to the minus 13 to 10 to the minus 1 volts. "
       "The points of Euler's method lie on a gentle straight line, from about 0.07 volts at 5 steps to 0.0012 "
       "volts at 320 steps: the error halves when the steps double. The points of the method of Runge and Kutta "
       "lie on a steep straight line, from about 10 to the minus 5 volts at 5 steps to 6 times 10 to the minus "
       "13 volts at 320 steps: the error falls by 16 when the steps double.")


@figure("e1-06-rc-steps", size=(WIDE, 2.3), alt=ALT)
def rc_steps(c):
    lx = np.log10(N)
    f = ph.Frame(c, (0.6, 2.6), (-13, -1), box=(0, 0, 3.2, 2.1))
    f.axes("N", r"\text{error}", "", "V", xticks=list(lx), xticklabels=[str(int(n)) for n in N],
           yticks=[-13, -11, -9, -7, -5, -3, -1],
           yticklabels=["10^{-13}", "10^{-11}", "10^{-9}", "10^{-7}", "10^{-5}", "10^{-3}", "10^{-1}"])
    for col, color, name, pos in (("error_euler", "ink", r"\text{Euler}\ \propto 1/N", "above"),
                                  ("error_rk4", "accent", r"\text{RK4}\ \propto 1/N^4", "above right")):
        ly = np.log10(D[col])
        f.curve((lx, ly), color=color, width=style.CTRL)
        for x, y in zip(lx, ly, strict=True):
            f.point(x, y, color=color)
        c.label(f(lx[3], ly[3]), name, pos=pos, size="footnotesize", color=color)
