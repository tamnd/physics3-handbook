"""E1, Chapter 12, fig:mxw-exr-leaky. The voltage V = 9.0 exp(-t/tau) V across a disconnected film capacitor, with
tau = 40 min, from t = 0 to 150 min. The dot marks (40 min, 9.0/e = 3.3 V), with grey lines to the axes."""

import math

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

TAU, V0 = 40.0, 9.0

ALT = ("A graph of the voltage across a charged capacitor against the time, from 0 to 150 minutes. The voltage falls "
       "from 9 volts along an exponential curve. A dot at 40 minutes and 3.3 volts has grey lines to the two axes.")


@figure("e1-12-exr-leaky", size=(WIDE * 0.75, 2.0), alt=ALT)
def exr_leaky(c):
    f = ph.Frame(c, (0, 150), (0, 10), box=(0, 0, 3.2, 2.0))
    f.axes("t", "V", xunit="min", yunit="V", xticks=[0, 40, 80, 120], yticks=[0, 3, 6, 9])
    f.curve(lambda t: V0 * math.exp(-t / TAU), 0, 150, color="accent")
    v = V0 / math.e
    c.helper(f(TAU, 0), f(TAU, v))
    c.helper(f(0, v), f(TAU, v))
    f.point(TAU, v, color="accent")
