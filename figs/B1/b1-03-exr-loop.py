"""B1, Chapter 3, fig:bnc-exr-loop, exr:bnc-loop. The force of the floor on a model tennis ball against its squash x,
from 0 to 8 mm. The upper curve is the squash, F = 250 N (x / 8 mm)^(3/2), with an arrow to the right; the lower
curve is the spring back, F = 250 N (x / 8 mm)^3, with an arrow to the left. Both end at 250 N at 8 mm. The shaded
area between them is the energy lost. The asserts check the work in the squash, 0.8 J, the work given back, 0.5 J,
the loss, 0.3 J, and e = sqrt(0.5/0.8) = 0.7906 (eq:bnc-loop-area)."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

FM, XM = 250.0, 8.0               # N, mm


def up(x):
    return FM * (x / XM) ** 1.5


def down(x):
    return FM * (x / XM) ** 3


XS = np.linspace(0, XM, 801)
W_IN = float(np.trapezoid([up(x) for x in XS], XS)) / 1000      # J
W_OUT = float(np.trapezoid([down(x) for x in XS], XS)) / 1000
assert abs(W_IN - FM * XM / 2.5 / 1000) < 1e-6 and abs(W_OUT - FM * XM / 4 / 1000) < 1e-6
assert round(W_IN, 3) == 0.8 and round(W_OUT, 3) == 0.5 and round(W_IN - W_OUT, 3) == 0.3
assert round(math.sqrt(W_OUT / W_IN), 4) == 0.7906

ALT = ("A graph of the force F in newtons, from 0 to 250, against the squash x in millimetres, from 0 to 8. Two curves "
       "start at zero and end together at 250 newtons at 8 millimetres. The upper curve, labelled squash, rises "
       "steadily and has a small arrow that points to the right. The lower curve, labelled spring back, stays low and "
       "then rises steeply, and has a small arrow that points to the left. The area between the curves is shaded.")


@figure("b1-03-exr-loop", size=(3.4, 2.3), aspect="auto", alt=ALT)
def loop(c):
    ph.plot_frame(c, 0, 8, 0, 250, x="x", xunit="mm", y="F", yunit="N", xticks=[0, 2, 4, 6, 8],
                  yticks=[0, 50, 100, 150, 200, 250])
    xs = np.linspace(0, XM, 201)
    c.region([(x, up(x)) for x in xs] + [(x, down(x)) for x in xs[::-1]], color="accent")
    c.curve([(x, up(x)) for x in xs], color="accent")
    c.curve([(x, down(x)) for x in xs], color="accent")
    c.path([(x, up(x)) for x in np.linspace(3.4, 4.2, 9)], color="accent", arrow="->")
    c.path([(x, down(x)) for x in np.linspace(6.6, 5.8, 9)], color="accent", arrow="->")
    c.text((3.8, up(3.8)), "squash", pos="above left")
    c.text((6.2, down(6.2)), "spring back", pos="below right")
