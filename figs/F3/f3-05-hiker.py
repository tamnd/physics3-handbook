"""F3, Chapter 5, fig:grd-hiker. A trail with switchbacks on a hillside, from the numbers of sec:grd-directional.

(a) A plane hillside h = 0.40 y (y to the north, in m), as grey bands with contour lines every 10 m, 25 m apart on
the map. The gradient points north with the length 0.40. A trail (accent) of slope G = 0.10 runs at
theta = arccos(G/0.40) = 75.5 degrees to the gradient (asserted), in two legs of 240 m across the map, with one
switchback; the fall line is the dashed line straight up. (b) The height along each of them against the distance
walked: the fall line climbs 0.40 m per metre and the trail 0.10 m per metre, to the same height.
"""

import math

import numpy as np
from _f3_05 import sample, shade

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S, G = 0.40, 0.10
THETA = math.degrees(math.acos(G / S))
assert abs(THETA - 75.5) < 0.05
BOX = (0.0, 270.0, 0.0, 135.0)
TAN = math.tan(math.radians(90 - THETA))          # the rise on the map per metre across it
LEG = 240.0
X0, Y0 = 15.0, 4.0
TRAIL = np.array([(X0, Y0), (X0 + LEG, Y0 + LEG * TAN), (X0, Y0 + 2 * LEG * TAN)])
LTRAIL = 2 * LEG / math.cos(math.atan(TAN))
H = S * (TRAIL[-1][1] - Y0)                        # the height that both climb
assert abs(G * LTRAIL - H) < 0.05
FALLX = 135.0


def h(x, y):
    return S * y


GRID = sample(h, BOX, 60)

ALT = ("(a) A map of a hillside that rises to the north, shaded grey, darker higher up, with straight contour "
       "lines across it every 10 metres of height. An arrow grad h points north. A coloured trail climbs from the "
       "lower left to the right at a small angle to the contour lines, turns back at a switchback, and climbs to "
       "the upper left. The angle theta between the trail and grad h is marked. A dashed line goes straight up "
       "the hill: the fall line. (b) A graph of the height against the distance walked: a steep straight line for "
       "the fall line, which reaches about 50 metres after about 120 metres, and a coloured line of a quarter of "
       "the slope for the trail, which reaches the same height after about 500 metres.")


@figure("f3-05-hiker", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.05), share=False, alt=ALT)
def hiker(a, b):
    shade(a, GRID, [10, 20, 30, 40, 50], width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True)
    a.path([(FALLX, Y0), (FALLX, TRAIL[-1][1])], color="ink", width=style.VECTOR, dash="dashed")
    a.text((FALLX, BOX[3]), "fall line", pos="above", size="footnotesize")
    a.path(TRAIL, color="accent", width=style.CURVE)
    for p, q in ((TRAIL[0], TRAIL[1]), (TRAIL[1], TRAIL[2])):
        m = p + 0.55 * (q - p)
        d = (q - p) / np.hypot(*(q - p)) * 8
        a.path([m - d, m + d], color="accent", width=style.CURVE, arrow="->")
    a.text(TRAIL[1], "switchback", pos="right", size="footnotesize")
    pg = np.array([45.0, 48.0])
    a.path([pg, pg + (0, 40)], color="ink", width=style.VECTOR, arrow="->")
    a.label(pg + (0, 40), r"\nabla h", pos="above", halo=True)
    pt = TRAIL[0] + 0.4 * (TRAIL[1] - TRAIL[0])
    a.path([pt, pt + (0, 30)], color="ink", width=style.CTRL, dash="dashed")
    a.angle(pt, TRAIL[1], pt + (0, 30), label=r"\theta", r=14)
    a.caption = "the map"

    f = ph.Frame(b, (0, 520), (0, 60), box=(0, 0, 2.9, 1.65))
    f.axes("s", "h", "m", "m", xticks=[0, 100, 200, 300, 400, 500], yticks=[0, 20, 40, 60])
    lf = H / S
    f.curve(([0, lf], [0, H]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve(([0, LTRAIL], [0, H]))
    b.text(f(lf, H), "fall line", pos="above", size="footnotesize")
    b.text(f(300, G * 300), "trail", pos="below right", size="footnotesize", color="accent")
    b.helper(f(lf, H), f(LTRAIL, H))
    b.caption = "the height along the way"
