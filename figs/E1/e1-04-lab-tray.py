"""E1, Chapter 4, fig:pot-tray-setup. The lab of the salt-water tray: the set-up and the model profiles.

The tray, the electrodes and the battery are those of fig:pot-opening: a tray 30 cm by 20 cm, electrodes of
radius 2.5 cm with their centres at (7.5, 10) and (22.5, 10) cm, at 9 V and 0 V, and insulating walls. The model is
Laplace's equation in the plane of the water, solved by _e1_04.relax on a grid of 2.5 mm cells. It assumes that
the electrodes hold their full potentials (no drop at the metal and water surfaces) and that the water is a uniform
layer. (b) V along the centre line y = 10 cm and along the line y = 17.5 cm, 2.5 cm from the wall. Values quoted in
the lab: 5.23 V and 3.77 V at x = 14 and 16 cm on the centre line, so E = 0.73 V/cm at the centre; 4.5 V at
x = 15 cm on every line; 7.83, 6.67, 4.50, 2.33, 1.17 V at x = 5, 10, 15, 20, 25 cm on y = 17.5 cm.
"""

import numpy as np
from _e1_04 import bilinear, grad, relax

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
assert abs(f(14, 10) - 5.23) < 0.005 and abs(f(16, 10) - 3.77) < 0.005
assert abs(-grad(f, 15, 10, 0.05)[0] - 0.73) < 0.005
assert all(abs(f(15, y) - 4.5) < 0.005 for y in (2, 10, 17.5, 19.9))
assert [round(f(x, 17.5), 2) for x in (5, 10, 15, 20, 25)] == [7.83, 6.67, 4.5, 2.33, 1.17]

ALT = ("Two panels. The first shows the set-up from above: a clear box on squared paper with about a centimetre of "
       "salt water, two round tins as electrodes joined to the plus and minus terminals of a 9 volt battery, and a "
       "multimeter whose common lead goes to the minus tin and whose probe touches the water. The second is a graph "
       "of the model potential against the position x across the tray, from 0 to 30 centimetres. Along the centre "
       "line it is flat at 9 volts in the left tin, falls steeply near it, passes 4.5 volts at the middle with a "
       "gentle slope, and falls steeply to 0 at the right tin. Along a line near the wall it falls more gently, from "
       "about 8 volts to about 1 volt, through the same 4.5 volts at the middle.")


@figure("e1-04-lab-tray", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.1), alt=ALT)
def lab_tray(a, b):
    a.rounded_rect(-0.6, -0.6, W + 0.6, H + 0.6, 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.88))
    for x in range(2, 30, 2):                     # the squared paper under the box
        a.path([(x, 0), (x, H)], color="muted", width=style.GRID)
    for y in range(2, 20, 2):
        a.path([(0, y), (W, y)], color="muted", width=style.GRID)
    for ctr, col, sign in ((P, "accent", "+"), (M, "ink", "-")):
        a.circle(ctr, R, color=col, width=style.CURVE, fill=tint(col, 0.75))
        a.label(ctr, sign, pos="center", color=col, gap=0)
    yb = H + 3.5
    ph.wire(a, [(P[0], P[1] + R), (P[0], yb), (12.5, yb)])
    ph.battery(a, (17.5, yb), (12.5, yb), r"9\ \mathrm{V}", cells=1, size=0.8, plate=1.1, side=-1)
    ph.wire(a, [(17.5, yb), (M[0], yb), (M[0], M[1] + R)])
    # the multimeter below the tray: COM to the minus tin, the probe in the water
    probe = (12.0, 6.0)
    ym = -4.5
    ph.wire(a, [(M[0], M[1] - R), (M[0], ym), (19.0, ym)])
    ph.meter(a, (19.0, ym), (12.0, ym), kind="V", r=1.4)
    ph.wire(a, [(12.0, ym), probe])
    a.point(probe, color="ink", r=2.2)
    a.text((M[0], ym), "COM", pos="right", size="footnotesize")
    a.text(probe, "probe", pos="left", size="footnotesize", halo=True)
    a.caption = "the set-up"
    g = ph.Frame(b, (0, 30), (0, 9), box=(0, 0, 3.2, 2.2))
    g.axes("x", "V", "cm", "V", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 3, 6, 9])
    for x0, x1 in ((P[0] - R, P[0] + R), (M[0] - R, M[0] + R)):
        b.region([g(x0, 0), g(x1, 0), g(x1, 9), g(x0, 9)], color="muted", k=0.85)
    g.curve(lambda x: f(x, 10.0), 0, 30, color="accent", n=600)
    g.curve(lambda x: f(x, 17.5), 0, 30, color="ink", dash="dashed", n=300)
    g.point(15, 4.5, color="ink")
    b.text(g(17.2, 6.3), r"$y = 10\,\mathrm{cm}$", pos="right", color="accent", size="footnotesize", halo=True)
    b.text(g(26.0, 2.4), r"$y = 17.5\,\mathrm{cm}$", pos="above", size="footnotesize", halo=True)
    b.caption = r"the model $V$ along two lines"
