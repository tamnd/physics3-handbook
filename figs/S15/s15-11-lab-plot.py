"""S15, Chapter 11, fig:moi-lab-plot (lab:moi-race, sec:moi-race-lab). The simulated readings of the rolling race
(LAB_* of _s15_11d.py): the mean time of each body over the run of 1.20 m, against its predicted I/(m r^2), with
error bars of 0.03 s, and the closed form t = sqrt(2 d (1 + I/(m r^2))/(g sin theta)) as a curve from 0 to 1. All
four points sit above the curve, since the model has a rolling loss and the drag of the air; the light empty can is
furthest above.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _s15_11d import LAB_D, LAB_GS, LAB_K, LAB_MEAN, t_closed  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert LAB_MEAN == (1.75, 2.03, 2.28, 2.41)
assert f"{t_closed(0.0, LAB_D, LAB_GS):.2f}" == "1.68" and f"{t_closed(1.0, LAB_D, LAB_GS):.2f}" == "2.38"

NAMES = ("full can", "solid ball", "roll of tape", "empty can")
POS = ("below", "left", "left", "above")

ALT = ("A graph of the time t in seconds, from 1.6 to 2.5, against I over m r squared, from 0 to 1. A curve, the"
       " closed form, rises from 1.68 seconds at 0 to 2.38 seconds at 1. Four simulated points with short error "
       "bars sit above the curve: the full can at 0.04 and 1.75 seconds, the solid ball at 0.4 and 2.03 seconds,"
       " the roll of tape at 0.79 and 2.28 seconds, and the empty can at 0.9 and 2.41 seconds, the furthest "
       "above.")


@figure("s15-11-lab-plot", size=(3.9, 2.1), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0, 1.0), (1.6, 2.5), box=(0, 0, 2.9, 1.6))
    f.axes("I/(m r^2)", "t", "", "s", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[1.6, 1.8, 2.0, 2.2, 2.4],
           over=(0.15, 0.12))
    f.curve(lambda k: t_closed(k, LAB_D, LAB_GS), 0.0, 1.0, color="accent")
    f.errorbars(list(LAB_K), list(LAB_MEAN), yerr=[0.03] * 4, color="ink", r=0.01)
    for k, t, name, pos in zip(LAB_K, LAB_MEAN, NAMES, POS):
        f.point(k, t, r=2.0)
        if pos == "below":
            c.text(f(k + 0.02, t - 0.06), name, pos="right")
        elif pos == "above":
            c.text(f(k, t + 0.03), name, pos=pos)
        else:
            c.text(f(k, t), name, pos=pos)
