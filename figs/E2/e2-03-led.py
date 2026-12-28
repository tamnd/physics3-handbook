"""E2, Chapter 3, fig:dio-led. An LED on 5.0 V through its series resistor, and the curves of three diodes.

(a) The circuit of Example ex:dio-led-resistor: a USB supply of 5.0 V, a resistor of 330 ohm and a red LED. (b) The
forward curves of the 1N4148 (the model of _e2_03), of the red TLDR5800 [vishay2015redled] and of the green TLHG4400
[vishay2023greenled] (the models with n = 1.9 and 2.0 through their typical voltages at 20 mA, 1.8 V and 2.4 V), and
the load line of 5.0 V and 330 ohm. It crosses the red curve at 1.77 V and 9.8 mA, the green one at 2.35 V and 8.0 mA,
and the 1N4148 at 0.75 V and 12.9 mA.
"""

import math

from _e2_01 import diode
from _e2_03 import N_GREEN, N_RED, R_LED, V_GREEN, V_RED, V_USB, i_of_v, led_i, led_v, operating_point, v_of_i

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def crossing(n: float, v20: float) -> float:
    """The voltage where the load line of V_USB and R_LED meets the LED model, by bisection."""
    lo, hi = 1.0, V_USB
    for _ in range(80):
        mid = (lo + hi) / 2
        if led_i(mid, n, v20) > (V_USB - mid) / R_LED:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


VR, VG = crossing(N_RED, V_RED), crossing(N_GREEN, V_GREEN)
IR, IG = (V_USB - VR) / R_LED * 1e3, (V_USB - VG) / R_LED * 1e3      # mA
VD, ID = operating_point(V_USB, R_LED)
assert abs(VR - 1.765) < 0.002 and abs(IR - 9.80) < 0.01 and abs(IG - 8.02) < 0.01 and abs(ID - 12.9e-3) < 0.1e-3

ALT = ("Two panels. The first is a circuit: a USB supply of 5.0 volts, a resistor of 330 ohms along the top wire, and "
       "an LED from the top wire down to the bottom wire, pointing down, with two small arrows leaving it for its "
       "light. The second is a graph of current, from 0 to 20 milliamperes, against voltage, from 0 to 5 volts. Three "
       "steep curves rise one after another: a small silicon diode near 0.7 volts, the red LED near 1.8 volts and the "
       "green LED near 2.4 volts. A straight load line falls from 15 milliamperes at zero volts to zero at 5 volts. It "
       "crosses the red curve at 9.8 milliamperes and the green curve at 8.0 milliamperes.")


def led(c, p, q, label: str | None = None, side: int = 1):
    """An LED from the anode p to the cathode q: the diode symbol and two arrows that leave it on the side opposite
    the label."""
    diode(c, p, q, label, side=side)
    d = (q[0] - p[0], q[1] - p[1])
    length = math.hypot(*d)
    u = (d[0] / length, d[1] / length)
    n = (-side * u[1], side * u[0])
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    for k in (-0.08, 0.1):
        s = (m[0] + k * u[0] - 0.22 * n[0], m[1] + k * u[1] - 0.22 * n[1])
        e = (s[0] + 0.2 * (u[0] - n[0]), s[1] + 0.2 * (u[1] - n[1]))
        c.path([s, e], color="ink", width=0.8, arrow="->")


@figure("e2-03-led", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def led_fig(a, b):
    ph.battery(a, (0, 0.45), (0, 0.95), r"5.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    a.text((-0.29, 0.38), "USB", pos="left", size="footnotesize")
    ph.wire(a, [(0, 0.95), (0, 1.4), (0.2, 1.4)])
    ph.resistor(a, (0.2, 1.4), (1.1, 1.4), r"330\ \Omega", size=0.55)
    ph.wire(a, [(1.1, 1.4), (1.5, 1.4), (1.5, 1.15)])
    led(a, (1.5, 1.15), (1.5, 0.4), None, side=-1)
    a.text((1.27, 0.78), "red", pos="left", size="footnotesize")
    ph.wire(a, [(1.5, 0.4), (1.5, 0.0), (0, 0.0), (0, 0.45)])
    ph.current(a, (1.5, 0.0), (0.2, 0.0), label="I", side=-1, t=0.5, length=0.25)
    a.caption = "the circuit"

    f = ph.Frame(b, (0, 5.0), (0, 20), box=(0, 0, 2.3, 1.6))
    f.axes("V", "I", "V", "mA", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 5, 10, 15, 20])
    f.curve(lambda v: 1e3 * i_of_v(v), 0, v_of_i(20e-3), color="muted", width=style.VECTOR, n=300)
    f.curve(lambda v: 1e3 * led_i(v, N_RED, V_RED), 1.2, led_v(20e-3, N_RED, V_RED), n=300)
    f.curve(lambda v: 1e3 * led_i(v, N_GREEN, V_GREEN), 1.8, led_v(20e-3, N_GREEN, V_GREEN), color="ink",
            width=style.VECTOR, n=300)
    # the names beside their curves; a halo keeps the grid lines at whole volts off the words
    b.text(f(v_of_i(3e-3) + 0.08, 3), "1N4148", pos="right", size="footnotesize", color="muted", halo=True)
    b.text(f(led_v(17e-3, N_RED, V_RED) - 0.05, 17), "red", pos="left", size="footnotesize", color="accent")
    b.text(f(led_v(17e-3, N_GREEN, V_GREEN) + 0.05, 17), "green", pos="right", size="footnotesize", halo=True)
    f.curve(lambda v: 1e3 * (V_USB - v) / R_LED, 0, V_USB, color="ink", width=style.CTRL)
    b.text(f(3.3, 1e3 * (V_USB - 3.3) / R_LED), "load line", pos="above right", size="footnotesize", halo=True)
    f.point(VD, 1e3 * ID, r=1.6, color="muted")
    f.point(VR, IR, r=1.8)
    b.label(f(VR, IR), r"9.8\ \mathrm{mA}", pos="below left", size="footnotesize", color="accent", halo=True)
    f.point(VG, IG, r=1.8, color="ink")
    b.label(f(VG, IG), r"8.0\ \mathrm{mA}", pos="above right", size="footnotesize", halo=True)
    b.caption = "three curves and one load line"
