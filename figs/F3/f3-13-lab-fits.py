"""F3, Chapter 13, fig:sod-lab-fits. The fits of lab:sod-rc-rlc to the simulated readings of _f3_13.

(a) ln(5 - V) for the RC readings up to 2.5 s (V in volts, dots) and the least-squares line of _f3_13.rc_fit,
whose slope -1/tau gives tau = 0.9631 s (accent). (b) The RLC capacitor voltage, twice the converter voltage, from
0 to 3.2 ms: the first 201 of the 400 readings, one every 16 us (dots); the final value V_f = 4.990 V, the mean of
the last 100 readings (dashed, muted); and the envelope V_f +- A exp(-gamma t) from the first extreme on (accent),
where ln A and -gamma are the least-squares line through ln |V - V_f| at the extremes of _f3_13.rlc_extremes,
gamma = 725.7 1/s.
"""

import math

import numpy as np

from _f3_13 import RC_DT, RC_N, RLC_DT, RLC_N, line, rc_fit, rc_volts, rlc_extremes, rlc_volts
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A0, B0, _, _ = rc_fit()
TAU = -1 / B0
T_RC = np.arange(RC_N) * RC_DT
V_RC = rc_volts()
KEEP = T_RC <= 2.5 + 1e-9

VF, EXT = rlc_extremes()
_ea, _eb, _, _ = line([t for t, _ in EXT], [math.log(s) for _, s in EXT])
GAMMA, AMP = -_eb, math.exp(_ea)
T_RLC = np.arange(RLC_N) * RLC_DT * 1e3
V_RLC = rlc_volts()
SHOW = T_RLC <= 3.2 + 1e-9

assert round(TAU, 4) == 0.9631 and round(VF, 3) == 4.990 and round(GAMMA, 1) == 725.7
assert 8.0 < V_RLC.max() < 9.5 and V_RLC.min() >= 0

ALT = ("(a) Dots of the logarithm of 5 minus the voltage against the time from 0 to 2.5 seconds, falling in a "
       "straight row from about 1.6 to about minus 1, with a straight line through them. (b) Dots of the capacitor "
       "voltage of the RLC circuit against the time from 0 to 3.2 milliseconds. They rise from zero to nearly 9 "
       "volts, swing back to about 1 volt, and ring about 5 volts with a shrinking swing. A dashed line marks the "
       "final value near 5 volts and two solid curves above and below it close in on it and touch the extremes.")


@figure("f3-13-lab-fits", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lab_fits(a, b):
    f = ph.Frame(a, (0, 2.5), (-1.3, 1.9), box=(0, 0, 2.3, 1.5))
    f.axes("t", "\\ln(5 - V)", "s", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[-1, 0, 1], grid=False)
    f.curve(lambda t: A0 + B0 * t, 0, 2.5, color="accent", n=2)
    for t, v in zip(T_RC[KEEP], V_RC[KEEP]):
        f.point(float(t), math.log(5 - float(v)), r=1.4)
    a.caption = "RC"

    g = ph.Frame(b, (0, 3.2), (0, 10), box=(0, 0, 2.3, 1.5))
    g.axes("t", "V", "ms", "V", xticks=[0, 0.8, 1.6, 2.4, 3.2], yticks=[0, 5, 10], grid=False)
    b.segment(g(0, VF), g(3.2, VF), color="muted", width=style.CTRL, dash="dashed")
    for sgn in (1, -1):
        g.curve(lambda t, s=sgn: VF + s * AMP * math.exp(-GAMMA * t * 1e-3), EXT[0][0] * 1e3, 3.2, color="accent",
                width=style.CTRL)
    for t, v in zip(T_RLC[SHOW], V_RLC[SHOW]):
        g.point(float(t), float(v), r=0.9)
    b.caption = "RLC"
