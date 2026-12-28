"""E2, Chapter 3, fig:dio-zener. The curve of a Zener diode and a reference built from one.

(a) The curve of a Zener diode of 5.1 V, the BZX55C5V1 [vishay2024bzx55], drawn from the model of _e2_03: the forward
curve of a small silicon diode, and in reverse almost no current down to the breakdown, then a nearly vertical line
that passes 5 mA at -5.1 V with the slope of 1/(35 ohm). (b) The reference of Example ex:dio-zener: a battery of 9.0 V,
680 ohm, the Zener diode in reverse, and a load of 1.0 mA across it. The resistor carries (9.0 - 5.1)/680 = 5.74 mA,
of which the Zener diode takes 4.7 mA.
"""

import math

from _e2_01 import black_box, diode
from _e2_03 import I_OUT, I_ZT, R_SER, V_BAT, V_Z, zener_i

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

I_SER = (V_BAT - V_Z) / R_SER
assert abs(I_SER - 5.74e-3) < 0.01e-3 and abs(I_SER - I_OUT - 4.7e-3) < 0.05e-3

ALT = ("Two panels. The first is a graph of the current of a Zener diode against its voltage, from minus 6.5 to plus "
       "1.2 volts. For positive voltage the curve rises steeply near 0.7 volts, like any silicon diode. For negative "
       "voltage it lies on the axis down to about minus 5 volts and then falls almost straight down: the breakdown. "
       "A point marks minus 5 milliamperes at minus 5.1 volts. The second panel is a circuit: a battery of 9.0 volts, "
       "a resistor of 680 ohms, and the Zener diode from the bottom wire up to the top wire, with its bar at the top, "
       "so in reverse. A box marked load sits across the diode. Arrows mark 5.7 milliamperes in the resistor, 4.7 "
       "milliamperes down through the diode and 1.0 milliampere through the load.")


def zener(c, p, q, label: str | None = None, size: float = 0.3, side: int = 1):
    """A Zener diode from the anode p to the cathode q: the diode symbol with the two ends of its bar bent, one back
    towards the anode and one on towards the cathode."""
    diode(c, p, q, label, size=size, side=side)
    d = (q[0] - p[0], q[1] - p[1])
    length = math.hypot(*d)
    u = (d[0] / length, d[1] / length)
    n = (-u[1], u[0])
    h, w, k = size / 2, 0.55 * size, 0.3 * size
    m = ((p[0] + q[0]) / 2 + h * u[0], (p[1] + q[1]) / 2 + h * u[1])
    for s in (1, -1):
        end = (m[0] + s * w * n[0], m[1] + s * w * n[1])
        c.path([end, (end[0] - s * k * u[0], end[1] - s * k * u[1])], color="ink", width=0.9)


def bisect(f, lo: float, hi: float) -> float:
    """The root of f between lo and hi, where f changes sign."""
    for _ in range(80):
        mid = (lo + hi) / 2
        if (f(lo) < 0) == (f(mid) < 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@figure("e2-03-zener", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def zener_fig(a, b):
    f = ph.Frame(a, (-6.5, 1.2), (-12, 4), box=(0, 0, 2.2, 1.6))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "mA", xticks=[-6, -4, -2, 1], xticklabels=["-6", "-4", "-2", "1"],
           yticks=[-10, -5], yat=0, xat=0, grid=False, over=0.12)
    lo = bisect(lambda v: zener_i(v) + 12e-3, -6.5, -5.0)
    hi = bisect(lambda v: zener_i(v) - 4e-3, 0.3, 1.2)
    f.curve(lambda v: 1e3 * zener_i(v), lo, hi, n=900)
    f.point(-V_Z, -1e3 * I_ZT, r=1.6, color="ink")
    a.label(f(-V_Z, -1e3 * I_ZT), r"(-5.1\ \mathrm{V},\ -5\ \mathrm{mA})", pos="left", size="footnotesize")
    a.text(f(-5.45, -10.5), "breakdown", pos="left", size="footnotesize", color="accent")
    a.text(f(0.75, 2.5), "forward", pos="left", size="footnotesize", color="accent")
    a.caption = "the curve"

    ph.battery(b, (0, 0.45), (0, 0.95), r"9.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(b, [(0, 0.95), (0, 1.5), (0.2, 1.5)])
    ph.resistor(b, (0.2, 1.5), (1.0, 1.5), r"680\ \Omega", size=0.55)
    ph.wire(b, [(1.0, 1.5), (1.4, 1.5), (1.4, 1.2)])
    ph.current(b, (1.0, 1.5), (1.4, 1.5), label=r"5.7\ \mathrm{mA}", side=-1, t=0.5, length=0.22)
    zener(b, (1.4, 0.35), (1.4, 1.2), r"5.1\ \mathrm{V}", side=1)
    ph.wire(b, [(1.4, 0.35), (1.4, 0.0)])
    ph.current(b, (1.4, 0.35), (1.4, 0.0), label=r"4.7\ \mathrm{mA}", side=1, t=0.5, length=0.2)
    ph.junction(b, (1.4, 1.5))
    ph.junction(b, (1.4, 0.0))
    ph.wire(b, [(1.4, 1.5), (2.3, 1.5), (2.3, 1.1)])
    black_box(b, 2.05, 0.6, 2.55, 1.1, "load")
    ph.wire(b, [(2.3, 0.6), (2.3, 0.0), (0, 0.0), (0, 0.45)])
    ph.current(b, (2.3, 0.6), (2.3, 0.0), label=r"1.0\ \mathrm{mA}", side=1, t=0.5, length=0.2)
    b.caption = "a reference of 5.1 V"
