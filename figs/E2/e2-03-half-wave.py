"""E2, Chapter 3, fig:dio-half-wave. The half-wave rectifier and its waveforms.

(a) A source of a sine of amplitude V_p (the secondary of a transformer), one diode and a load R_L. (b) Over 40 ms
at 50 Hz, the source v = V_p sin(wt) with V_p = 12.7 V, thin, and the load voltage, thick: v - V_F while v > V_F
with the fixed drop V_F = 1.0 V, and zero while the diode blocks.
"""

import math

from _e2_01 import diode
from _e2_02 import ac_source
from _e2_03 import F_MAINS, V_F, V_P

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(V_P - 12.73) < 0.01

ALT = ("Two panels. The first is a circuit: a source of a sine on the left, a diode along the top wire pointing "
       "right, and a load resistor R L on the right. The second is a graph of "
       "voltage against time over 40 milliseconds. A thin sine swings between plus and minus 12.7 volts. A thick "
       "line follows the positive half-cycles about 1 volt lower, peaking at 11.7 volts, and stays at zero during "
       "the negative half-cycles.")


def v(t_ms: float) -> float:
    return V_P * math.sin(2 * math.pi * F_MAINS * t_ms / 1000)


@figure("e2-03-half-wave", size=(FULL, 1.9), panels=2, share=False, ratios=(1.0, 1.9), alt=ALT)
def half_wave(a, b):
    ac_source(a, (0, 0), (0, 1.2), "v", side=1)
    ph.wire(a, [(0, 1.2), (0.3, 1.2)])
    diode(a, (0.3, 1.2), (1.1, 1.2))
    ph.wire(a, [(1.1, 1.2), (1.5, 1.2)])
    ph.resistor(a, (1.5, 1.2), (1.5, 0), r"R_\mathrm{L}", size=0.6, side=1)
    ph.wire(a, [(1.5, 0), (0, 0)])
    a.caption = "the circuit"
    f = ph.Frame(b, (0, 40), (-14, 14), box=(0, 0, 3.0, 1.5))
    f.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[-12.7, 0, 11.7],
           yticklabels=["-12.7", "0", "11.7"], xat=-14, grid=False)
    b.path([f(0, 0), f(40, 0)], color="light", width=style.GRID)
    f.curve(v, 0, 40, color="ink", width=style.CTRL, n=400)
    f.curve(lambda t: max(v(t) - V_F, 0.0), 0, 40, n=800)
    b.text(f(26, -11.5), "source", pos="right", size="footnotesize")
    b.text(f(5, 11.7), "load", pos="above", size="footnotesize", color="accent")
    b.caption = "the voltages"
