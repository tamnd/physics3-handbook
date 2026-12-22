"""Q1, Chapter 4, fig:pho-led-iv. The current against the voltage of six LEDs from the simulated sample record of
lab:pho-led-planck (not a measurement), on a logarithmic axis of the current; the dashed line marks 1 mA."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import LED_R, LEDS, led_current  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the current in milliamperes, from 0.1 to 20 on a logarithmic axis, against the voltage across "
       "the LED from 1.6 to 3.4 volts. Six rows of six dots, each joined by a line, rise from left to right. They "
       "are labelled red, orange, yellow, green, blue and violet from left to right. The red row starts near 1.74 "
       "volts and the violet row near 2.86 volts. A horizontal dashed line at 1 milliampere crosses all six rows.")

AT = (0.1, 0.2, 0.5, 1, 2, 5, 10, 20)
POS = ("left", "below", "right", "below", "below", "below")


@figure("q1-04-led-iv", size=(FULL, 2.6), alt=ALT)
def led_iv(c):
    g = ph.Frame(c, (1.6, 3.4), (-1, math.log10(20)), box=(0, 0, 5.0, 2.4))
    g.axes(r"V_\mathrm{b}", "I", "V", "mA", xticks=[1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4],
           yticks=[math.log10(v) for v in AT], yticklabels=[f"{v:g}" for v in AT])
    c.segment(g(1.6, 0), g(3.4, 0), color="muted", width=style.CTRL, dash="dashed")
    for (name, _, vbs), pos in zip(LEDS, POS, strict=True):
        ys = [math.log10(led_current(v, r)) for v, r in zip(vbs, LED_R, strict=True)]
        g.curve((list(vbs), ys), color="accent", width=style.VECTOR)
        for v, y in zip(vbs, ys, strict=True):
            g.point(v, y, color="accent", r=1.8)
        k = -1 if pos == "above left" else 0
        c.text(g(vbs[k], ys[k]), name, pos=pos, gap=4)
