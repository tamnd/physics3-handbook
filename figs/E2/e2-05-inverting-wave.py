"""E2, Chapter 5, fig:opa-inverting-wave. The output of the amplifier of fig:opa-single-supply, gain -10 about
V_ref = 2.5 V, over two periods of 1 kHz, measured from the ground.

(a) 0.20 V in amplitude gives 2.5 V - 2.0 V sin(wt): from 0.5 V to 4.5 V, upside down. (b) 0.30 V asks for 3.0 V, from
-0.5 V to 5.5 V; the MCP6002 stops 25 mV from each supply [microchip2020mcp6002], at 0.025 V and 4.975 V, and the tops
of the sine are cut flat. The largest input that fits is 2.475 V / 10 = 0.2475 V.
"""

import math

from _e2_05 import V_HI, V_LO, V_REF, clip

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GAIN = -10
assert abs(V_REF + GAIN * 0.20 - 0.5) < 1e-12 and abs(V_REF - GAIN * 0.20 - 4.5) < 1e-12
assert abs((V_HI - V_REF) / -GAIN - 0.2475) < 1e-9

ALT = ("Two graphs of the output voltage, from 0 to 5 volts, against the time, from 0 to 2 milliseconds. A dashed "
       "line runs across each at 2.5 volts, V ref. In the first, for 0.20 volts in, the output is a sine that starts "
       "downwards and swings between 0.5 and 4.5 volts. In the second, for 0.30 volts in, a thin grey sine asks for "
       "minus 0.5 to 5.5 volts, but the output stops at 4.975 and 0.025 volts, so its tops and bottoms are flat.")


def panel(c, amp: float, top_label: bool):
    f = ph.Frame(c, (0, 2), (-0.7, 5.7), box=(0, 0, 2.05, 1.75))
    f.axes("t", r"v_\mathrm{out}", "ms", "V", xticks=[0, 1, 2], yticks=[0, 2.5, 5], yticklabels=["0", "2.5", "5"],
           xat=-0.7)
    c.path([f(0, V_REF), f(2, V_REF)], color="ink", width=style.CTRL, dash="dashed")
    if top_label:
        c.label(f(2, V_REF), r"V_\mathrm{ref}", pos="right", size="footnotesize")
    wave = lambda t: V_REF + GAIN * amp * math.sin(2 * math.pi * t)  # noqa: E731
    if amp * -GAIN > V_HI - V_REF:
        f.curve(wave, 0, 2, n=400, color="muted", width=style.CTRL)
        for v in (V_LO, V_HI):
            c.path([f(0, v), f(2, v)], color="muted", width=style.CTRL, dash="dotted")
    f.curve(lambda t: clip(wave(t)), 0, 2, n=400)


@figure("e2-05-inverting-wave", size=(FULL, 2.1), panels=2, alt=ALT)
def inverting_wave(a, b):
    panel(a, 0.20, True)
    a.caption = "an input of 0.20 V"
    panel(b, 0.30, True)
    b.label((2.05, 1.75 * (V_HI + 0.7) / 6.4), r"4.975\ \mathrm{V}", pos="right", size="footnotesize", gap=3)
    b.caption = "an input of 0.30 V"
