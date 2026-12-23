"""F4, Chapter 5, fig:lpl-exr-sampling. The first peak of the lab ring and a parabola through three samples.

The model vstep of _f4_05 (ink) over 0.6 to 1.6 ms, sampled every 110 us from t = 0 (accent dots). The highest sample
reads 6.7310 V at 1.10 ms; the parabola through the samples at 0.99, 1.10 and 1.21 ms (dashed) has its top at
6.7515 V near 1.0486 ms, against the true peak 6.7546 V at 1.0472 ms (dot ringed; all asserted).
"""

import numpy as np
from _f4_05 import TPEAK, VPEAK, vstep

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

DT = 0.11
TS = np.arange(0, 16) * DT
VS = vstep(TS * 1e-3)
i = int(np.argmax(VS))
assert round(TS[i], 2) == 1.10 and round(float(VS[i]), 4) == 6.7310
CO = np.polyfit(TS[i - 1:i + 2], VS[i - 1:i + 2], 2)
TTOP = -CO[1] / (2 * CO[0])
VTOP = float(np.polyval(CO, TTOP))
assert round(VTOP, 4) == 6.7515 and round(TTOP, 4) == 1.0486
T = np.linspace(0.6, 1.6, 401)
V = vstep(T * 1e-3)
T, V = T[V >= 6.2], V[V >= 6.2]
TP = np.linspace(0.82, 1.36, 109)
TP = TP[np.polyval(CO, TP) >= 6.2]

ALT = ("A graph of the capacitor voltage against time from 0.6 to 1.6 milliseconds, near the first peak. A curve "
       "rises to a peak of 6.755 volts at 1.047 milliseconds and falls. Coloured dots mark samples every 0.11 "
       "milliseconds; the highest, at 1.10 milliseconds, is a little below the peak. A dashed parabola through the "
       "three highest dots has its top almost at the peak.")


@figure("f4-05-exr-sampling", size=(WIDE, 1.9), alt=ALT)
def exr_sampling(c):
    f = ph.Frame(c, (0.6, 1.6), (6.2, 6.85), box=(0, 0, 3.2, 1.65))
    f.axes("t", "v_C", "ms", "V", xticks=[0.6, 0.8, 1.0, 1.2, 1.4, 1.6], yticks=[6.2, 6.4, 6.6, 6.8], grid=False)
    f.curve((T, V), color="ink", width=style.VECTOR)
    f.curve((TP, np.polyval(CO, TP)), color="ink", width=style.CTRL, dash="dashed")
    for t, v in zip(TS, VS):
        if 0.6 <= t <= 1.6 and v >= 6.2:
            f.point(t, v, r=1.8, color="accent")
    f.point(TPEAK * 1e3, VPEAK, r=2.6, hollow=True)
    c.label(f(TPEAK * 1e3, VPEAK), "6.755\\,\\mathrm{V}", pos="above left", size="small", gap=4)
    c.label(f(1.10, float(VS[i])), "6.731\\,\\mathrm{V}", pos="right", size="small", gap=4)
