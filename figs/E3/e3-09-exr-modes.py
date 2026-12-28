"""E3, Chapter 9, fig:fpi-exr-modes (exr:fpi-mode-count). The gain curve of a helium-neon laser against the offset
nu - nu_0 (GHz) from the centre of the line, -2 to 2: a Gaussian of peak 1 and full width 1.5 GHz at half height
(gain of _e3_09). The loss is the dashed line at the height where the curve crosses +-0.6 GHz,
exp(-4 ln 2 (0.6/1.5)^2) = 0.642 (asserted), so the gain is above the loss over a band 1.2 GHz wide; the band under
the curve is shaded and its width marked. Below the axis, a comb of modes 1.0 GHz apart (L = 15.0 cm gives
c / (2L) = 999 MHz), placed with one mode at +0.3 GHz so that only that one falls in the band; one spacing is
marked c/(2L), with no number (the reader finds it).
"""

import math

import numpy as np

from _e3_07 import W
from _e3_09 import gain
from phb.figlib import figure, style
from phb.figlib import physics as ph

XB = 0.6
LOSS = float(gain(XB))
assert round(LOSS, 3) == 0.642 and abs(LOSS - math.exp(-4 * math.log(2) * (0.6 / 1.5) ** 2)) < 1e-12
COMB = [-1.7, -0.7, 0.3, 1.3]
assert sum(abs(x) < XB for x in COMB) == 1

BOX = (0.0, 0.0, 3.3, 1.3)
YC = -0.42                     # the base line of the comb (data units, below the tick labels)
HC = 0.17                      # the height of a tooth

ALT = ("A graph of the gain of a helium-neon laser against the offset of the frequency from the centre of the "
       "line, from minus 2 to 2 gigahertz. A bell shaped curve reaches its peak at the centre. A dashed line, the "
       "loss, crosses the curve at minus 0.6 and 0.6 gigahertz; the band between them, under the curve, is shaded "
       "and marked 1.2 gigahertz. Below the axis is a comb of modes, evenly spaced, with one spacing marked "
       "c over 2 L; one tooth of the comb lies inside the band, a little right of the centre.")


@figure("e3-09-exr-modes", size=(W(0.75), 1.9), alt=ALT)
def exr_modes(c):
    f = ph.Frame(c, (-2, 2), (0, 1.1), box=BOX)
    f.axes(r"\nu - \nu_0", "", "GHz", xticks=[-2, -1, 0, 1, 2], yticks=[], grid=False)
    c.text(f(-2, 1.1) + (0.0, 0.25), "gain", pos="right", gap=4)
    xs = np.linspace(-XB, XB, 121)
    band = [f(-XB, 0)] + [f(x, float(gain(x))) for x in xs] + [f(XB, 0)]
    c.path(band, color=None, fill="accent!20", closed=True)
    xg = np.linspace(-2, 2, 401)
    f.curve((xg, gain(xg)), color="ink", width=style.VECTOR)
    c.segment(f(-2, LOSS), f(2, LOSS), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(2, LOSS), "loss", pos="right", gap=3)
    c.text(f(1.2, float(gain(1.2))), "gain curve", pos="above right", gap=2)
    yd = 0.3
    c.path([f(-XB, yd), f(XB, yd)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(0, yd), r"1.2\ \mathrm{GHz}", pos="above", gap=2)
    # the comb of modes, below the tick labels
    c.segment(f(-2, YC), f(2, YC), color="ink", width=style.CTRL)
    for x in COMB:
        c.segment(f(x, YC), f(x, YC + HC), color="accent", width=style.CURVE)
    c.text(f(-2, YC), "modes", pos="left", gap=4)
    ph.dimension(c, f(1.3, YC - 0.06), f(0.3, YC - 0.06), r"c/(2L)")
