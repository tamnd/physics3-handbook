"""E2, Chapter 4, fig:trn-flyback. The current of the relay coil when the transistor turns off at t = 0.

(a) The coil, 70 ohm and 0.10 H, from 5.0 V to the collector, with a 1N4148 across it. (b) The coil current, 68.6 mA
at first. With the diode it goes round through the diode, L di/dt = -(R i + V_D(i)), with the 1N4148 model of
Chapter 3; it falls with the time constant L/R = 1.4 ms at first and reaches zero after 2.9 ms, while the collector
stays below 5.0 V + 0.84 V. With no diode the collector rises until the transistor breaks down; drawn here for a
breakdown at 60 V, so that 55 V lies across the coil, the current is gone in 0.12 ms, and the energy of the coil,
0.24 mJ, goes into the transistor.
"""

import math

from _e2_01 import diode, ground
from _e2_03 import v_of_i
from _e2_04 import L_COIL, R_BASE, R_COIL, V_CC, V_CE_SAT, npn

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

I0 = (V_CC - V_CE_SAT) / R_COIL
V_BR = 60.0


def with_diode(dt: float = 1e-7):
    ts, cs, i, t = [0.0], [I0], I0, 0.0
    while i > 1e-6:
        i -= (R_COIL * i + v_of_i(i)) / L_COIL * dt
        t += dt
        if len(ts) < 2 or t - ts[-1] >= 2e-5:
            ts.append(t)
            cs.append(max(i, 0.0))
    return ts, cs


TS, CS = with_diode()
T_NONE = L_COIL / R_COIL * math.log(1 + R_COIL * I0 / (V_BR - V_CC))
assert abs(L_COIL / R_COIL - 1.43e-3) < 0.01e-3 and abs(TS[-1] - 2.9e-3) < 0.05e-3 and abs(v_of_i(I0) - 0.84) < 0.01
assert abs(T_NONE - 0.12e-3) < 0.005e-3 and abs(0.5 * L_COIL * I0 ** 2 - 0.235e-3) < 0.001e-3
assert R_BASE == 470.0

ALT = ("Two panels. The first is a circuit: a coil of 70 ohms and 0.10 henries hangs from plus 5 volts to the "
       "collector of an npn transistor, whose emitter is grounded and whose base is fed through 470 ohms. A diode "
       "sits across the coil, pointing up towards plus 5 volts. The second is a graph of the coil current, from 0 to "
       "70 milliamperes, against time, from minus 2.5 to 4 milliseconds. Before time zero the current is steady "
       "at 69 milliamperes. With the diode it then falls along a smooth curve and reaches zero near 2.9 "
       "milliseconds, while the collector stays near 5.8 volts. With no diode, a dashed line drops almost straight "
       "down to zero in about 0.1 milliseconds, while the collector jumps to the breakdown of the transistor.")


@figure("e2-04-flyback", size=(FULL, 2.2), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def flyback(a, b):
    t = npn(a, (0.9, 0.55), s=0.6)
    ph.wire(a, [(0.0, 0.55), (0.1, 0.55)])
    ph.resistor(a, (0.1, 0.55), (0.55, 0.55), None, size=0.35)
    a.label((0.32, 0.65), r"470\ \Omega", pos="above", size="scriptsize")
    ph.wire(a, [(0.55, 0.55), t["B"]])
    x = t["C"][0]
    ph.wire(a, [t["E"], (x, 0.05)])
    ground(a, (x, 0.05))
    ph.wire(a, [t["C"], (x, 1.1)])
    ph.inductor(a, (x, 1.1), (x, 1.75), None, size=0.6)
    a.label((x + 0.15, 1.5), r"70\ \Omega", pos="right", size="scriptsize")
    a.label((x + 0.15, 1.32), r"0.10\ \mathrm{H}", pos="right", size="scriptsize")
    ph.wire(a, [(x, 1.75), (x, 2.0)])
    ph.junction(a, (x, 1.0))
    ph.junction(a, (x, 1.87))
    ph.wire(a, [(x, 1.0), (x - 0.45, 1.0), (x - 0.45, 1.15)])
    diode(a, (x - 0.45, 1.15), (x - 0.45, 1.7), size=0.24)
    ph.wire(a, [(x - 0.45, 1.7), (x - 0.45, 1.87), (x, 1.87)])
    a.point((x, 2.0), None, hollow=True, r=2.0)
    a.label((x, 2.0), r"+5\ \mathrm{V}", pos="right", size="footnotesize")
    a.label((x + 0.05, 0.98), r"V_\mathrm{C}", pos="right", size="footnotesize")
    a.caption = "the coil and its diode"

    f = ph.Frame(b, (-2.5, 4.0), (0, 80), box=(0, 0, 2.6, 1.6))
    f.axes("t", "i", "ms", "mA", xticks=[0, 1, 2, 3, 4], yticks=[0, 20, 40, 60, 80], grid=False, yat=-2.5)
    f.curve(([-2.5, 0.0] + [1e3 * s for s in TS], [1e3 * I0, 1e3 * I0] + [1e3 * i for i in CS]))
    f.curve(([0.0, 1e3 * T_NONE], [1e3 * I0, 0.0]), color="ink", width=style.VECTOR, dash="dashed")
    b.text(f(1.4, 60), "with the diode:", pos="right", size="scriptsize", color="accent", halo=True)
    b.label(f(1.45, 50), r"V_\mathrm{C} < 5.9\ \mathrm{V}", pos="right", size="scriptsize", color="accent", halo=True)
    b.text(f(-0.12, 24), "no diode:", pos="left", size="scriptsize")
    b.text(f(-0.12, 13), "breakdown", pos="left", size="scriptsize")
    b.caption = "the coil current after the turn-off"
