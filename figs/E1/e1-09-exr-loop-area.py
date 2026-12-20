"""E1, Chapter 9, fig:mmt-exr-loop-area (exr:mmt-loop-area). A model of the hysteresis loop of a transformer steel,
drawn on a grid of squares of 20 A/m by 0.25 T; it is a model, not a measurement. The branches are
B = B_s tanh((H +- H_c)/w) with B_s = 1.5 T, H_c = 40 A/m and w = 20 A/m, traced between H = -160 and +160 A/m. The
area of the loop, the integral of the upper branch minus the lower branch over H, is computed here (assert: about
240 J/m^3, which is 48 squares of 5 J/m^3)."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style

BS, HC, W, HM = 1.5, 40.0, 20.0, 160.0
H = np.linspace(-HM, HM, 3201)
UP = BS * np.tanh((H + HC) / W)
DN = BS * np.tanh((H - HC) / W)
AREA = float(np.sum((UP - DN)[:-1] + (UP - DN)[1:]) * 0.5 * (H[1] - H[0]))
SQUARE = 20.0 * 0.25
assert 235 < AREA < 245, AREA
assert abs(AREA / SQUARE - 48) < 1.5

ALT = ("A hysteresis loop of B against H on a grid of squares 20 amperes per metre wide and 0.25 tesla high. The "
       "loop runs from minus 160 to plus 160 amperes per metre and from minus 1.5 to plus 1.5 tesla. It crosses "
       "the H axis at about plus and minus 40 amperes per metre.")


@figure("e1-09-exr-loop-area", size=(FULL, 3.4), alt=ALT)
def loop_area(c):
    f = Frame(c, (-HM, HM), (-1.75, 1.75), (0, 0, 5.2, 3.0))
    for x in np.arange(-HM, HM + 1, 20):
        f.vline(x)
    for y in np.arange(-1.75, 1.76, 0.25):
        f.hline(y)
    f.axes(r"H\ (\mathrm{A/m})", r"B\ (\mathrm{T})", xticks=(-160, -80, 0, 80, 160), yticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5),
           nd=1, grid=False)
    f.curve(H, UP, color="accent")
    f.curve(H, DN, color="accent")
