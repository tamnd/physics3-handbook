"""E2, Chapter 5, fig:opa-slew. A follower of the MCP6002 asked for a sine of +-2.0 V about V_ref at 100 kHz.
The model: the output v moves at dv/dt = 2 pi f_GBW (v_in - v), clipped to +-S, with f_GBW = 1.0 MHz and
S = 0.6 V/us [microchip2020mcp6002], stepped by Euler with 1 ns from v = 0 for two periods to settle, and drawn over
the next two periods (20 us). The sine needs 2 pi f V_p = 1.26 V/us at its middle; the output is a triangle of
+-1.46 V that lags the sine. The limit eq:opa-slew for the largest sine on 5 V is 38.6 kHz.
"""

import math

from _e2_05 import GBW, SLEW, V_HI, V_REF

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F, VP, DT = 100e3, 2.0, 1e-9
assert abs(SLEW / (2 * math.pi * (V_HI - V_REF)) - 38.6e3) < 0.1e3
assert abs(2 * math.pi * F * VP - 1.257e6) < 0.001e6


def follow() -> list[tuple[float, float]]:
    """The output (t in us, v in V about V_ref) over 20 us, after 20 us to settle."""
    k, v, pts = 2 * math.pi * GBW, 0.0, []
    n = int(40e-6 / DT)
    for i in range(n):
        t = i * DT
        rate = max(-SLEW, min(SLEW, k * (VP * math.sin(2 * math.pi * F * t) - v)))
        v += rate * DT
        if t >= 20e-6 and i % 50 == 0:
            pts.append(((t - 20e-6) * 1e6, v))
    return pts


OUT = follow()
PEAK = max(v for _, v in OUT)
assert abs(PEAK - 1.46) < 0.01 and abs(min(v for _, v in OUT) + 1.46) < 0.01

ALT = ("A graph of voltage about V ref against time from 0 to 20 microseconds, the voltage from minus 2.5 to plus 2.5 "
       "volts. A dashed sine of plus and minus 2.0 volts runs through two periods of 10 microseconds. A solid line, "
       "the output, runs in straight rising and falling lines between plus and minus 1.46 volts, a triangle that "
       "peaks a little after the sine does.")


@figure("e2-05-slew", size=(WIDE, 2.2), alt=ALT)
def slew(c):
    f = ph.Frame(c, (0, 20), (-2.5, 2.5), box=(0, 0, 3.2, 1.7))
    f.axes("t", r"v - V_\mathrm{ref}", "µs", "V", xticks=[0, 5, 10, 15, 20],
           xticklabels=["0", "5", "10", "15", "20"], yticks=[-2, -1, 0, 1, 2],
           yticklabels=["-2", "-1", "0", "1", "2"], grid=True)
    f.curve(lambda t: VP * math.sin(2 * math.pi * F * t * 1e-6), 0, 20, n=400, color="ink", dash="dashed",
            width=style.CTRL)
    c.path([f(t, v) for t, v in OUT], color="accent", width=style.CURVE)
    c.label(f(2.5, VP), r"\mathrm{asked}", pos="above", size="footnotesize", gap=2)
    t_, v_ = min(OUT, key=lambda pt: abs(pt[0] - 10.5))         # on the rising ramp, clear of the dashed sine
    c.label(f(t_, v_), r"\mathrm{output}", pos="below right", size="footnotesize", gap=3, color="accent")
