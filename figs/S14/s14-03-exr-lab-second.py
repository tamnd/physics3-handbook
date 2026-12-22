"""S14, Chapter 3, fig:acc-exr-lab-second. A second run of the ramp lab on a steeper board, for exr:acc-lab-second
(SIMULATED readings).

RUN2_* in _s14_03b.py: hand times simulated from a true acceleration of 0.60 m/s^2 with a normal scatter of 0.05 s,
three times for each distance; the means are rounded to 0.01 s. The points are the distances against the squares of
the means, with no line, so that the reader draws it. A trend line has the slope 0.307 m/s^2, so a = 0.61 m/s^2.
"""

from _s14_03b import RAMP_X, RUN2_MEAN

from phb.figlib import figure
from phb.figlib import physics as ph

T2 = [t * t for t in RUN2_MEAN]
assert [f"{t:.2f}" for t in T2] == ["1.00", "2.04", "3.03", "4.04", "4.88"]

ALT = ("A graph of the distance Δx from 0 to 1.6 m against t squared from 0 to 5.5 s squared, on a fine grid. Five "
       "points rise from left to right, at 0.30, 0.60, 0.90, 1.20 and 1.50 m, close to a straight line. No line is "
       "drawn.")


@figure("s14-03-exr-lab-second", size=(4.0, 2.1), aspect="auto", alt=ALT)
def second(c):
    f = ph.Frame(c, (0, 5.6), (0, 1.7))
    f.axes("t^2", r"\Delta x", "s^2", "m", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5],
           xticklabels=["0", "", "1", "", "2", "", "3", "", "4", "", "5", ""],
           yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6],
           yticklabels=["0", "", "", "", "", "0.5", "", "", "", "", "1.0", "", "", "", "", "1.5", ""],
           over=(0.2, 0.08))
    for x, y in zip(T2, RAMP_X):
        f.point(x, y)
