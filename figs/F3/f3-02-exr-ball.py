"""F3, Chapter 2, fig:ser-exr-ball. The heights of a ball thrown up, read from a video (@exr:ser-ball-video).

The nine heights of the table of the exercise, 1.20 to 1.26 m at t = 0, 0.1, ..., 0.8 s, read to the nearest
centimetre, are dots with bars of +-0.005 m, smaller than the dots. The faint dashed curve is the least-squares
parabola y = 1.1993 + 4.0005 t - 4.9048 t^2, whose top is at 0.408 s, "near 0.41 s" in the caption (asserted). The
figure shows the readings only, not the speeds or the acceleration that the exercise asks for.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = np.arange(9) / 10
Y = np.array([1.20, 1.55, 1.80, 1.96, 2.02, 1.97, 1.83, 1.60, 1.26])
C2, C1, C0 = np.polyfit(T, Y, 2)
TOP = -C1 / (2 * C2)
assert round(C0, 4) == 1.1993 and round(C1, 4) == 4.0005 and round(C2, 4) == -4.9048
assert round(TOP, 3) == 0.408 and round(TOP, 2) == 0.41

ALT = ("A graph of the height y, in metres from 1.1 to 2.1, against the time t from 0 to 0.8 s. Nine dots, one every "
       "0.1 s, at 1.20, 1.55, 1.80, 1.96, 2.02, 1.97, 1.83, 1.60 and 1.26 m. A faint dashed parabola passes close "
       "to all of them, with its top between 0.4 and 0.5 s, nearer 0.4.")


@figure("f3-02-exr-ball", size=(3.6, 2.4), alt=ALT)
def ball(c):
    f = ph.Frame(c, (-0.02, 0.85), (1.1, 2.1), box=(0, 0, 3.0, 2.1))
    f.axes("t", "y", "s", "m", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[1.2, 1.4, 1.6, 1.8, 2.0], over=0.25)
    f.curve(lambda t: C0 + C1 * t + C2 * t * t, 0, 0.8, color="muted", width=style.CTRL, dash="dashed")
    f.errorbars(T, Y, yerr=0.005, cap=0, r=2.0)
