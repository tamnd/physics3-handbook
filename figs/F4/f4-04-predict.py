"""F4, Chapter 4, fig:dlt-predict. Two short pushes on a swing at rest.

(a) A rectangle of 40 N for 0.05 s. (b) A triangle that lasts 0.20 s with the peak 20 N. The two have the same
area, 2.0 N s (asserted), which the text does not say before exr:dlt-predict-check. The swing has the period 3.0 s.
"""

import numpy as np
from _f4_04 import running

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TR = np.array([-0.05, 0.0, 0.0, 0.05, 0.05, 0.30])
FR = np.array([0, 0, 40, 40, 0, 0.0])
TT = np.array([-0.05, 0.0, 0.10, 0.20, 0.30])
FT = np.array([0, 0, 20, 0, 0.0])
assert abs(running(TR, FR)[-1] - 2.0) < 1e-12 and abs(running(TT, FT)[-1] - 2.0) < 1e-12

ALT = ("Two graphs of force against time from 0 to 0.3 seconds. (a) A tall narrow rectangle of 40 newtons that "
       "lasts 0.05 seconds. (b) A low wide triangle that rises to 20 newtons at 0.1 seconds and falls back to 0 at "
       "0.2 seconds.")


@figure("f4-04-predict", size=(WIDE, 1.6), panels=2, share=False, alt=ALT)
def predict(a, b):
    for c, t, F, cap in ((a, TR, FR, "the short push"), (b, TT, FT, "the long push")):
        f = ph.Frame(c, (-0.05, 0.3), (0, 45), box=(0, 0, 1.8, 1.2))
        f.axes("t", "F", "s", "N", xticks=[0, 0.1, 0.2, 0.3], yticks=[0, 20, 40], grid=False)
        f.curve((t, F), color="accent", width=style.CURVE)
        c.caption = cap
