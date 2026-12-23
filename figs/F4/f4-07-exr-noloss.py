"""F4, Chapter 7, fig:sep-exr-noloss (exr:sep-lab-noloss). The top sensor of the lab against three models.

The corrected readings of the top sensor (x = 30 cm) of the run of _f4_07b, every 60 s from 0 to 20 min (dots); the
model with the loss, D = 9.79e-5 m^2/s and beta = 9.0e-4 1/s (accent); the model without loss with the diffusivity
lambda/kappa1^2 = 1.308e-4 m^2/s from the rate, between Ta = 19.936 C and Ta + U = 69.92 C (dashed); and the model
without loss with the handbook value 9.79e-5 m^2/s between 20 C and 70 C (dotted). At 600 s and 1200 s: the readings
49.00 and 53.94 C, the dashed curve 62.52 and 69.06 C, the dotted one 57.28 and 67.46 C (asserted).
"""

import numpy as np
from _f4_07 import L_AL, quarter
from _f4_07b import CORR, D_NOLOSS, T_LAB, TA_FIT, U_FIT, lab_model

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TOP = CORR[:, 3]
KEEP = (T_LAB >= 0) & (T_LAB % 60 == 0)
TT = np.linspace(0, 1200, 241)
WITH = np.array([float(lab_model(L_AL, t)) for t in TT])
FAST = np.array([float(quarter(L_AL, t, D=D_NOLOSS, top=TA_FIT + U_FIT, start=TA_FIT)) for t in TT])
BOOK = np.array([float(quarter(L_AL, t)) for t in TT])
_i = {t: int(np.where(T_LAB == t)[0][0]) for t in (600, 1200)}
assert [round(float(TOP[_i[t]]), 2) for t in (600, 1200)] == [49.00, 53.94]
assert [round(float(FAST[k]), 2) for k in (120, 240)] == [62.52, 69.06]
assert [round(float(BOOK[k]), 2) for k in (120, 240)] == [57.28, 67.46]

ALT = ("The reading of the top sensor in degrees Celsius against the time from 0 to 20 minutes, with a thin line at "
       "70. The dots rise from 20 and level off near 54, on the highlighted curve of the model with the loss. A dashed "
       "curve rises faster and reaches 69 by 20 minutes; a dotted curve rises more slowly than the dashed one and "
       "reaches 67. Both lie well above the dots after 5 minutes.")


@figure("f4-07-exr-noloss", size=(WIDE, 1.9), alt=ALT)
def exr_noloss(c):
    f = ph.Frame(c, (0, 20), (15, 75), box=(0, 0, 3.0, 1.6))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 5, 10, 15, 20], yticks=[20, 40, 60, 70], grid=False)
    c.path([f(0, 70), f(20, 70)], color="muted", width=style.CTRL)
    f.curve((TT / 60, BOOK), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((TT / 60, FAST), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((TT / 60, WITH), color="accent", width=style.CURVE)
    for t, v in zip(T_LAB[KEEP], TOP[KEEP]):
        f.point(float(t) / 60, float(v), r=1.6)
