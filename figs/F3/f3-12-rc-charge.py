"""F3, Chapter 12, fig:fod-rc-charge. A capacitor charges through a resistor (ex:fod-rc-charge).

(a) The circuit: a battery of emf E = 9.0 V, a switch, R = 10 kOhm and C = 100 microfarad in one loop. (b) The voltage
of the capacitor V = E (1 - exp(-t/RC)) of eq:fod-rc-solution after the switch closes at t = 0, from 0 to 5 s, with
RC = 1.000 s (accent); the level E (muted, dashed); the tangent at t = 0 (ink, dashed), which reaches E at t = RC;
and the dot at t = RC, V = 5.689 V (asserted), 0.632 of E.
"""

import math

from _f3_12 import EMF, RC

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V1 = EMF * (1 - math.exp(-1))
assert round(V1, 3) == 5.689 and round(1 - math.exp(-1), 3) == 0.632

ALT = ("(a) A circuit of one loop: a battery on the left side, a closed switch and a resistor R along the top, and a "
       "capacitor C on the right side. (b) A graph of the voltage of the capacitor against the time from 0 to 5 "
       "seconds. The curve starts at zero, rises steeply and then levels off toward a dashed line at 9 volts. A "
       "dashed straight line, the tangent at the start, reaches 9 volts at 1 second. A dot on the curve at 1 second "
       "marks 5.69 volts.")


@figure("f3-12-rc-charge", size=(FULL, 2.1), panels=2, ratios=(0.75, 1.25), share=False, alt=ALT)
def rc_charge(a, b):
    a.view(-0.7, 2.1, -0.3, 1.9)
    p, q, r, s = (0, 0), (0, 1.4), (1.4, 1.4), (1.4, 0)
    ph.battery(a, p, q, label="\\mathcal{E}")
    ph.switch(a, q, (0.65, 1.4), label="S", closed=True, size=0.4)
    ph.resistor(a, (0.65, 1.4), r, label="R", size=0.55)
    ph.capacitor(a, r, s, label="C")
    ph.wire(a, [s, p])
    a.caption = "the circuit"

    f = ph.Frame(b, (0, 5), (0, 10), box=(0, 0, 2.8, 1.6))
    f.axes("t", "V", "s", "V", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 3, 6, 9], grid=False)
    b.segment(f(0, EMF), f(5, EMF), color="muted", width=style.CTRL, dash="dashed")
    b.segment(f(0, 0), f(RC, EMF), color="ink", width=style.VECTOR, dash="dashed")
    b.segment(f(RC, 0), f(RC, V1), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda t: EMF * (1 - math.exp(-t / RC)), 0, 5, color="accent")
    f.point(RC, V1, r=1.9, color="accent")
    b.label(f(RC, V1), "0.632\\,\\mathcal{E}", pos="right", gap=4)
    b.label(f(5, EMF), "\\mathcal{E}", pos="above", gap=2)
    b.caption = "the voltage of the capacitor"
