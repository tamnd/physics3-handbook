"""E2, Chapter 4, fig:trn-esp32. A pin of an ESP32 switches a red LED from 5.0 V through a 2N7000, as in Example
ex:trn-esp32.

The pin gives 3.3 V through a gate resistor of 220 ohm, which keeps the first rush of current into the gate below
15 mA; a resistor of 100 kilohm holds the gate at the ground while the pin floats during a reset. The drain switches
the red LED of fig:dio-led with its 330 ohm from 5.0 V. With the typical part of _e2_04 (2.66 ohm at 3.3 V) the LED
takes 9.7 mA and sits at 1.76 V, and the transistor drops 26 mV.
"""

import math

from _e2_01 import black_box, diode, ground, terminal
from _e2_03 import N_RED, R_LED, V_RED, V_USB, led_i
from _e2_04 import V_ESP, fet_ron, nmos

from phb.figlib import figure
from phb.figlib import physics as ph

R_GATE, R_PULL = 220.0, 100e3


def led_point(r: float) -> tuple[float, float]:
    """The voltage and current of the red LED on V_USB through the resistance r, by bisection."""
    lo, hi = 1.0, V_USB
    for _ in range(80):
        mid = (lo + hi) / 2
        if led_i(mid, N_RED, V_RED) > (V_USB - mid) / r:
            hi = mid
        else:
            lo = mid
    return lo, (V_USB - lo) / r


V_LED, I_LED = led_point(R_LED + fet_ron(V_ESP))
assert abs(I_LED - 9.7e-3) < 0.05e-3 and abs(I_LED * fet_ron(V_ESP) - 0.026) < 0.001
assert abs(V_ESP / R_GATE - 15e-3) < 0.1e-3

ALT = ("A circuit. On the left, a box marked ESP32 has a pin at 3.3 volts. The pin leads through a resistor of 220 "
       "ohms to the gate of an n-channel MOSFET, a 2N7000. From the gate a resistor of 100 kilohms goes down to the "
       "ground. The source goes down to the ground. The drain goes up, with an arrow of 9.7 milliamperes, through a "
       "red LED that points down and a resistor of 330 ohms, to a terminal at plus 5.0 volts.")


def led(c, p, q, side: int = 1):
    """An LED from the anode p to the cathode q, with two arrows of light that leave it on the side opposite side."""
    diode(c, p, q, None, side=side)
    d = (q[0] - p[0], q[1] - p[1])
    length = math.hypot(*d)
    u = (d[0] / length, d[1] / length)
    n = (-side * u[1], side * u[0])
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    for k in (-0.08, 0.1):
        s = (m[0] + k * u[0] - 0.22 * n[0], m[1] + k * u[1] - 0.22 * n[1])
        e = (s[0] + 0.2 * (u[0] - n[0]), s[1] + 0.2 * (u[1] - n[1]))
        c.path([s, e], color="ink", width=0.8, arrow="->")


@figure("e2-04-esp32", size=(3.6, 2.8), alt=ALT)
def esp32(c):
    t = nmos(c, (1.55, 0.95), s=0.6, names=False)
    # D on the left of its lead, so that it keeps clear of the arrow of the current on the right
    c.text((t["D"][0] - 0.04, 1.32), "D", pos="left", size="scriptsize", color="muted")
    c.text((t["S"][0] + 0.04, 0.58), "S", pos="right", size="scriptsize", color="muted")
    c.text((1.32, 0.86), "G", pos="above", size="scriptsize", color="muted")
    gy = t["G"][1]
    black_box(c, -0.75, 0.45, -0.05, 1.25, "ESP32")
    c.label((0.15, gy), r"3.3\ \mathrm{V}", pos="above", size="scriptsize")
    ph.wire(c, [(-0.05, gy), (0.25, gy)])
    ph.resistor(c, (0.25, gy), (0.8, gy), r"220\ \Omega", size=0.45)
    ph.wire(c, [(0.8, gy), t["G"]])
    ph.junction(c, (1.0, gy))
    ph.resistor(c, (1.0, gy), (1.0, 0.2), r"100\ \mathrm{k}\Omega", size=0.45, side=-1)
    ground(c, (1.0, 0.2))
    x = t["D"][0]
    ph.wire(c, [t["S"], (x, 0.2)])
    ground(c, (x, 0.2))
    c.text((x + 0.5, 0.95), "2N7000", pos="right", size="scriptsize", color="muted")
    ph.wire(c, [t["D"], (x, 1.5)])
    ph.current(c, (x, 1.5), t["D"], label=r"9.7\ \mathrm{mA}", side=1, length=0.12, off=0.12)
    led(c, (x, 1.9), (x, 1.5))
    c.text((x + 0.2, 1.7), "red LED", pos="right", size="scriptsize")
    ph.wire(c, [(x, 1.9), (x, 2.0)])
    ph.resistor(c, (x, 2.5), (x, 2.0), r"330\ \Omega", size=0.45)
    ph.wire(c, [(x, 2.5), (x, 2.6)])
    terminal(c, (x, 2.6), None)
    c.label((x, 2.6), r"+5.0\ \mathrm{V}", pos="left", size="footnotesize")
