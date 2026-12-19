"""E1, Chapter 4, fig:pot-mean-value. The potential at a point of empty space is the mean of the potentials round it.

The potential is that of the tray of fig:pot-opening (30 cm by 20 cm, electrodes of radius 2.5 cm at (7.5, 10) and
(22.5, 10) cm at 9 V and 0 V, insulating walls), computed by _e1_04.relax on a grid of 2.5 mm cells. (a) The node
(12.5, 14) cm and its four neighbours 1 cm away, with their computed values: 5.99 V at the node, and 6.57, 5.40,
6.13 and 5.87 V at the left, right, bottom and top neighbours, whose mean is 5.99 V (eq:pot-mean-value). (b) V on
the circle of radius 2 cm round the same point, against the angle theta from the +x direction, counterclockwise:
it runs from 4.80 V to 7.27 V, and its mean is 5.9925 V against 5.9923 V at the centre.
"""

import math

import numpy as np
from _e1_04 import bilinear, relax

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

W, H, h = 30.0, 20.0, 0.25
P, M, R = (7.5, 10.0), (22.5, 10.0), 2.5
nx, ny = int(W / h) + 1, int(H / h) + 1
X, Y = np.meshgrid(np.linspace(0, W, nx), np.linspace(0, H, ny))
plus = np.hypot(X - P[0], Y - P[1]) <= R
minus = np.hypot(X - M[0], Y - M[1]) <= R
V, SWEEPS = relax(plus | minus, np.where(plus, 9.0, 0.0), omega=1.95, tol=1e-7)
f = bilinear(V, (0.0, W, 0.0, H))

C0, RC = (12.5, 14.0), 2.0
V0 = f(*C0)
NB = {"left": f(11.5, 14.0), "right": f(13.5, 14.0), "below": f(12.5, 13.0), "above": f(12.5, 15.0)}
TH = np.linspace(0.0, 360.0, 721)
VC = np.array([f(C0[0] + RC * math.cos(math.radians(t)), C0[1] + RC * math.sin(math.radians(t))) for t in TH])
MEAN = float(VC[:-1].mean())
assert abs(V0 - 5.99) < 0.005 and abs(sum(NB.values()) / 4 - V0) < 0.005
assert abs(MEAN - V0) < 0.01
assert VC.min() < 4.85 and VC.max() > 7.2           # the caption: from about 4.8 V to 7.3 V

ALT = ("Two panels. The first is a node of a square grid with its four neighbours at the step h, labelled with "
       "their potentials from the tray of salt water: 5.99 volts at the node, and 6.57, 5.40, 6.13 and 5.87 volts "
       "at the neighbours, whose mean is 5.99 volts. The second is a graph of the potential on a circle of radius 2 "
       "centimetres round the same point, against the angle from 0 to 360 degrees. It rises to about 7.3 volts and "
       "falls to about 4.8 volts, and a dashed line at its mean, 5.99 volts, passes through a dot at the value at the "
       "centre.")


@figure("e1-04-mean-value", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.5), alt=ALT)
def mean_value(a, b):
    a.view(-1.6, 1.6, -1.5, 1.5)
    for t in (-1.0, 0.0, 1.0):
        a.path([(-1.5, t), (1.5, t)], color="muted", width=style.GRID)
        a.path([(t, -1.4), (t, 1.4)], color="muted", width=style.GRID)
    pos = {"left": (-1.0, 0.0), "right": (1.0, 0.0), "below": (0.0, -1.0), "above": (0.0, 1.0)}
    for k, p in pos.items():
        a.point(p, color="ink", r=2.4)
        a.label(p, f"{NB[k]:.2f}", pos={"left": "above", "right": "above", "below": "right",
                                         "above": "right"}[k], size="footnotesize")
    a.point((0, 0), color="accent", r=2.8)
    a.label((0, 0), f"{V0:.2f}", pos="above right", color="accent", size="footnotesize")
    a.label((0.5, 0.0), "h", pos="below", size="footnotesize")
    a.caption = r"$V_0$ is the mean of the four neighbours, in volts"
    g = ph.Frame(b, (0, 360), (4, 8), box=(0, 0, 3.6, 2.2))
    g.axes(r"\theta", "V", "°", "V", xticks=[0, 90, 180, 270, 360], yticks=[4, 5, 6, 7, 8])
    g.curve((TH, VC), color="accent")
    b.path([g(0, MEAN), g(360, MEAN)], color="ink", width=style.CTRL, dash="dashed")
    g.point(180, V0, color="ink")
    b.label(g(180, V0), r"V_0", pos="below right", size="footnotesize", halo=True)
    b.text(g(300, MEAN), "mean", pos="above", size="footnotesize", halo=True)
    b.caption = r"$V$ on a circle of radius $2\,\mathrm{cm}$"
