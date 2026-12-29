"""R1, Chapter 10, fig:dop-angle. The Doppler factor f/f_0 = 1/(gamma (1 - beta cos(theta))) of eq:dop-angle against
the angle theta between the motion of the source and the path of the light, in the frame of the receiver, from 0 to
180 degrees.

- beta = 0.2, solid: from 1.2247 at 0 to 0.8165 at 180 degrees; 1/gamma = 0.9798 at 90 degrees; no shift at
  theta_0 = 84.2 degrees (eq:dop-no-shift, cos(theta_0) = 0.1010).
- beta = 0.6, dashed: from 2 at 0 to 0.5 at 180 degrees; 1/gamma = 0.8 at 90 degrees; no shift at 70.5 degrees
  (cos(theta_0) = 1/3).
The horizontal line marks f = f_0 and the dotted vertical line 90 degrees. The dots mark the angles of no shift.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def factor(b, deg):
    g = 1 / math.sqrt(1 - b * b)
    return 1 / (g * (1 - b * math.cos(math.radians(deg))))


def no_shift(b):
    g = 1 / math.sqrt(1 - b * b)
    return math.degrees(math.acos((1 - 1 / g) / b))


assert round(factor(0.2, 0), 4) == 1.2247 and round(factor(0.2, 180), 4) == 0.8165
assert round(factor(0.2, 90), 3) == 0.980 and round(factor(0.6, 90), 3) == 0.800
assert abs(factor(0.6, 0) - 2) < 1e-12 and abs(factor(0.6, 180) - 0.5) < 1e-12
assert round(no_shift(0.2), 1) == 84.2 and round(no_shift(0.6), 1) == 70.5
for b in (0.2, 0.6):
    assert abs(factor(b, no_shift(b)) - 1) < 1e-12

X0, X1, Y0, Y1 = 0.0, 180.0, 0.4, 2.1
ALT = ("A graph with the angle theta across, from 0 to 180 degrees, and the factor f over f zero up, from 0.4 to "
       "2.1. A horizontal line marks the factor 1, and a dotted vertical line marks 90 degrees. Two falling curves "
       "start high at 0 degrees and end low at 180 degrees. The solid curve for 0.2 c falls gently from 1.22 to "
       "0.82 and crosses the factor 1 at a dot near 84 degrees. The dashed curve for 0.6 c falls steeply from 2 to "
       "0.5 and crosses the factor 1 at a dot near 70 degrees. At 90 degrees both curves lie below 1.")


@figure("r1-10-angle", size=(FULL, 2.7), aspect="auto", alt=ALT)
def angle(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0.0, 0.0, 4.2, 2.2))
    f.axes(r"\theta", r"f/f_0", xunit="°", xticks=[0, 30, 60, 90, 120, 150, 180],
           yticks=[0.5, 1.0, 1.5, 2.0], yticklabels=["0.5", "1", "1.5", "2"], grid=False)
    c.path([f(X0, 1.0), f(X1, 1.0)], color="muted", width=style.CONSTR)
    c.path([f(90.0, Y0), f(90.0, Y1)], color="muted", width=style.CONSTR, dash="dotted")
    n = 180
    ts = [X1 * i / n for i in range(n + 1)]
    f.curve((ts, [factor(0.2, t) for t in ts]), color="accent")
    f.curve((ts, [factor(0.6, t) for t in ts]), color="ink", width=style.VECTOR, dash="dashed")
    for b, col in ((0.2, "accent"), (0.6, "ink")):
        f.point(no_shift(b), 1.0, color=col, r=2.2)
    c.label(f(20.0, factor(0.6, 20.0)), "0.6c", pos="above right", gap=3)
    c.label(f(20.0, factor(0.2, 20.0)), "0.2c", pos="above right", gap=3, color="accent")
