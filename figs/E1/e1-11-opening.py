"""E1, Chapter 11, fig:lac-opening. The two questions of the chapter.

(a) The current after a switch connects a battery: through a resistor with no coil it jumps at once to its final value;
through a coil and the same resistance it grows as 1 - exp(-t/tau). (b) One tuned circuit with Q = 100, tuned to
999 kHz, and the medium-wave channels every 9 kHz (ITU Region 3). The current at the frequency f, for the same
voltage, is 1/sqrt(1 + Q^2 (f/f0 - f0/f)^2) of the current at f0; the two neighbours at 990 and 1008 kHz get about
half of it.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F0, Q = 999.0, 100.0
CHANNELS = [9.0 * k for k in range(101, 122)]      # 909 to 1089 kHz
assert 999.0 in CHANNELS and all(round(f / 9) * 9 == f for f in CHANNELS)


def response(f):
    return 1 / np.sqrt(1 + Q * Q * (f / F0 - F0 / f) ** 2)


assert 0.48 < float(response(1008.0)) < 0.49 and 0.48 < float(response(990.0)) < 0.49
assert float(response(981.0)) < 0.28 and float(response(1017.0)) < 0.28

ALT = ("Two graphs. The first shows the current against time after a switch closes. Through a resistor with no coil the "
       "current jumps at once to its final value. Through a coil it starts at zero and grows smoothly toward the "
       "same value. The second graph shows short bars for radio stations every 9 kilohertz from 909 to 1089 "
       "kilohertz, and a narrow peak of current centred on the station at 999 kilohertz. The two neighbours get "
       "about half the current and the others much less.")


@figure("e1-11-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (0, 5), (0, 1.15), box=(0, 0, 3.0, 2.4))
    f.axes("t/\\tau", "I/I_\\mathrm{f}", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1])
    f.curve(([0, 0, 5], [0, 1, 1]), color="ink", width=style.VECTOR, dash="dashed")
    a.text(f(3.4, 1.0), "resistor", pos="above", size="small")
    f.curve(lambda t: 1 - math.exp(-t), color="accent", n=200)
    a.text(f(2.2, 0.72), "coil", pos="below right", size="small", color="accent")
    a.caption = "the current after the switch closes"

    g = ph.Frame(b, (900, 1100), (0, 1.15), box=(0, 0, 3.2, 2.4))
    g.axes("f", "I/I_0", xunit="kHz", xticks=[900, 950, 1000, 1050, 1100], yticks=[0, 0.5, 1])
    for ch in CHANNELS:
        b.segment(g(ch, 0), g(ch, 0.18), color="muted", width=style.VECTOR)
    g.curve(lambda x: float(response(x)), color="accent", n=400)
    b.text(g(1072, 0.2), "stations", pos="above", size="small", color="mutedtext")
    b.caption = "one tuned circuit and many stations"
