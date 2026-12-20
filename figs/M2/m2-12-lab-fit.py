"""M2, Chapter 12, fig:itf-lab-fit. The path difference Delta (eq:itf-lab-delta) at the mean distance of each pair
of quiet places of the simulated readings of lab:itf-two-speakers (_m2_12f), against n + 1/2; the best line through
the origin, slope LAM_FIT = 0.1700 m (solid), and the line of slope 0.1715 m from the temperature (dashed grey).
The error bars are the uncertainty of each Delta from 2 cm on each position and 5 mm on d."""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _m2_12f import D, D_D, LAM, LAM_FIT, READ, SIG_X, delta

ALT = ("Simulated readings, not a measurement: the path difference in metres against n plus one half, for n "
       "equal to 0, 1 and 2. The three points, at 0.086, 0.249 and 0.428 metres, lie close to a straight line "
       "through the origin with the slope 0.1700 metres. A dashed line with the slope 0.1715 metres lies just "
       "above it. The middle point lies a little below both lines.")


def err(xm):
    e = 1e-5
    ex = (delta(xm + e) - delta(xm)) / e * SIG_X / math.sqrt(2)
    ed = (delta(xm, D + e) - delta(xm)) / e * D_D
    return math.hypot(ex, ed)


@figure("m2-12-lab-fit", size=(3.4, 2.7), aspect="auto", alt=ALT)
def fit(c):
    f = ph.Frame(c, (0, 3.0), (0, 0.5), box=(0, 0, 3.4, 2.9))
    f.axes("n + 1/2", "\\Delta", "", "m", xticks=[0, 0.5, 1.5, 2.5], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           grid=False, xticklabels=["0", "1/2", "3/2", "5/2"])
    f.curve(lambda q: LAM * q, 0, 2.9, color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda q: LAM_FIT * q, 0, 2.9)
    f.errorbars([r["q"] for r in READ], [r["delta"] for r in READ], yerr=[err(r["xm"]) for r in READ])
    c.label(f(2.9, LAM_FIT * 2.9), "\\lambda = 0.1700\\ \\mathrm{m}", pos="below right", gap=4)
    assert round(LAM_FIT, 4) == 0.1700
