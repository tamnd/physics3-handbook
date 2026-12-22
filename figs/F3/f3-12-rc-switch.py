"""F3, Chapter 12, fig:fod-rc-switch. The circuit of ex:fod-rc-charge with a switch that is closed and opened.

The emf in the loop is E = 9.0 V while the switch is on and 0 while the battery is switched out of the loop, so that
the capacitor discharges through R: on from 0 to 3 s, off from 3 to 5 s, on from 5 to 6 s, off from 6 to 9 s
(muted, dashed). The voltage of the capacitor (accent) follows each change with the time constant RC = 1.000 s:
in each stretch V = E_k + (V_k - E_k) exp(-(t - t_k)/RC), the solution of eq:fod-rc-solution from the value at the
start of the stretch. It is 8.552 V at 3 s, 1.157 V at 5 s and 6.115 V at 6 s (asserted). The voltage has no jumps.
"""

import math

from _f3_12 import EMF, RC

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

SWITCH = [(0.0, EMF), (3.0, 0.0), (5.0, EMF), (6.0, 0.0), (9.0, None)]


def volts(t: float) -> float:
    v = 0.0
    for (t0, e), (t1, _) in zip(SWITCH[:-1], SWITCH[1:]):
        if t <= t1:
            return e + (v - e) * math.exp(-(t - t0) / RC)
        v = e + (v - e) * math.exp(-(t1 - t0) / RC)
    return v


assert [round(volts(t), 3) for t in (3.0, 5.0, 6.0)] == [8.552, 1.157, 6.115]

ALT = ("A graph against the time from 0 to 9 seconds. A dashed line steps between 9 volts and zero: it is at 9 volts "
       "from 0 to 3 seconds, at zero from 3 to 5, at 9 again from 5 to 6 and at zero after 6. A smooth curve, the "
       "voltage of the capacitor, rises toward 9 volts, reaching about 8.6 at 3 seconds, then falls toward zero, "
       "to about 1.2 at 5 seconds, rises to about 6.1 at 6 seconds, and falls again. It bends at each switch but "
       "never jumps.")


@figure("f3-12-rc-switch", size=(WIDE, 2.0), alt=ALT)
def rc_switch(c):
    f = ph.Frame(c, (0, 9), (0, 10), box=(0, 0, 3.0, 1.55))
    f.axes("t", "V", "s", "V", xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], yticks=[0, 3, 6, 9], grid=False)
    pts = []
    for (t0, e), (t1, _) in zip(SWITCH[:-1], SWITCH[1:]):
        pts += [f(t0, e), f(t1, e)]
    c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    f.curve(volts, 0, 9, color="accent", n=450)
    for (t0, e), (t1, _) in zip(SWITCH[:-1], SWITCH[1:]):
        c.text(f((t0 + t1) / 2, EMF + 0.3), "on" if e else "off", pos="above")
