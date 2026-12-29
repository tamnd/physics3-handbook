"""M3, Chapter 8, fig:gyr-predict. The model top of _m3_08 drawn twice in space, in units of 1 cm, at the tilt of 30
degrees: (a) spun at the rate f, (b) spun at 2f. Each has the spin drawn as a turning arrow round its axis and the
circle on which the end of its spindle goes round the vertical, with an arrow for the sense of the precession. The
question of the prediction is which top goes round faster; sec:gyr-precession answers it."""

import numpy as np

import _m3_08 as k
from phb.figlib import WIDE, figure, style

ALT = ("Two identical spinning tops on a table, each leaning 30 degrees from the vertical, with a curved arrow round "
       "its axis for the spin. The left top spins at f, and the right top at 2 f. Around each, a dashed circle shows "
       "the path of the top of its axis about the vertical line through its tip, with an arrow for the direction.")


@figure("m3-08-predict", size=(WIDE, 2.2), panels=2, ratios=(1.0, 1.0), view=(-62, 18), alt=ALT)
def predict(a, b):
    for c, name in ((a, "f"), (b, "2f")):
        k.table(c, half=4.4)
        c.segment3((0, 0, 0), (0, 0, 6.8), color="muted", width=style.CONSTR, dash="dashed")
        e3 = k.axis(np.radians(110), k.TH0)
        k.top(c, e3)
        path = k.circle3((0, 0, 5.6 * np.cos(k.TH0)), (0, 0, 1), 5.6 * np.sin(k.TH0), n=97)
        for p, q in zip(path[:-1], path[1:]):
            c.segment3(p, q, color="muted", width=style.CTRL, dash="dashed")
        k.ring(c, 4.6 * e3, e3, 0.6, a0=200, a1=500, color="accent", width=style.VECTOR)
        k.ring(c, (0, 0, 5.6 * np.cos(k.TH0)), (0, 0, 1), 5.6 * np.sin(k.TH0), a0=170, a1=220, color="ink")
        c.caption = f"spin ${name}$"
