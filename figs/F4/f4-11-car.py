"""F4, Chapter 11, fig:grn-car. The corner of ex:grn-car under a passenger put on at once, over 0.2 s and over 1 s.

From _f4_11: F0 = 736 N, F0/k = 3.70 cm. (a) The load against t: a step at t = 0 (accent), a ramp over 0.2 s
(dashed) and over 1.0 s (dotted). (b) The sinking x = car_ramp(t, tau) in cm: the sudden load to 5.07 cm at 0.44 s,
the ramp over 0.2 s to 4.95 cm at 0.545 s (0.5446 on a finer step), the one over 1.0 s to 3.95 cm at 1.27 s
(asserted, on a step of 1 ms), the peaks as dots; all settle at 3.70 cm (thin line).
"""

import numpy as np

from _f4_11 import CK, F0, car_ramp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, 3, 3001)
RUNS = [(0.0, "accent", "solid", style.CURVE), (0.2, "ink", "dashed", style.VECTOR),
        (1.0, "ink", "dotted", style.VECTOR)]
END = 100 * F0 / CK


def peak(tau):
    x = 100 * car_ramp(TS, tau)
    i = int(np.argmax(x))
    return float(TS[i]), float(x[i])


PEAKS = [peak(tau) for tau, *_ in RUNS]
assert round(F0) == 736 and round(END, 2) == 3.70
assert [round(x, 2) for _, x in PEAKS] == [5.07, 4.95, 3.95]
assert max(abs(t - s) for (t, _), s in zip(PEAKS, (0.437, 0.545, 1.273))) < 0.002

ALT = ("(a) The load of 736 newtons against time: put on at once, a step; put on over 0.2 seconds, dashed; and over "
       "1 second, dotted. (b) How far the corner sinks, in centimetres, for each of the three: the sudden load "
       "overshoots to 5.07 centimetres at 0.44 seconds, the load over 0.2 seconds to 4.95, the load over 1 second "
       "only to 3.95, and all three settle at 3.70 centimetres, a thin line.")


@figure("f4-11-car", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def car(a, b):
    f = ph.Frame(a, (0, 3), (0, 900), box=(0, 0, 2.4, 1.6))
    f.axes("t", "F", "s", "N", xticks=[0, 1, 2, 3], yticks=[0, 736], grid=False)
    for tau, color, dash, width in RUNS:
        xs = [0, 0, 3] if tau == 0 else [0, tau, 3]
        ys = [0, F0, F0] if tau == 0 else [0, F0, F0]
        f.curve((xs, ys), color=color, dash=dash, width=width)
    a.caption = "the load"

    g = ph.Frame(b, (0, 3), (0, 6.0), box=(0, 0, 2.4, 1.6))
    g.axes("t", "x", "s", "cm", xticks=[0, 1, 2, 3], yticks=[0, 2, 3.70], yticklabels=["0", "2", "3.70"],
           grid=False)
    b.path([g(0, END), g(3, END)], color="muted", width=style.CONSTR)
    for (tau, color, dash, width), (t, x) in zip(RUNS, PEAKS):
        g.curve((TS, 100 * car_ramp(TS, tau)), color=color, dash=dash, width=width)
        g.point(t, x, color=color, r=1.8)
    b.label(g(*PEAKS[0]), "5.07", pos="above", size="small", gap=3)
    # Clear of 5.07, which sits straight above its own dot.
    b.label(g(PEAKS[1][0] + 0.12, PEAKS[1][1]), "4.95", pos="above right", size="small", gap=3)
    b.label(g(*PEAKS[2]), "3.95", pos="above", size="small", gap=3)
    b.caption = "the corner"
