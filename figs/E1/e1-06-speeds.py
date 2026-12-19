"""E1, Chapter 6, fig:cur-speeds. Four speeds in a copper wire, on a log scale.

For 1 A in a copper wire of 1 mm^2 (Example ex:cur-drift-copper): the drift speed v_d = 7.4e-5 m/s; the speed of
the random motion of the electrons that classical physics gives at 20 degrees C, sqrt(3 k_B T / m) = 1.2e5 m/s; the
Fermi speed that quantum physics gives for the electrons of copper, hbar (3 pi^2 n)^(1/3) / m = 1.6e6 m/s; the speed
of a signal along a cable, about two thirds of c, 2e8 m/s.
"""

import math

from _e1_06 import C_LIGHT, V_FERMI, V_THERMAL, drift_speed, log_axis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VD = drift_speed(1.0, 1e-6)
SPEEDS = [(VD, r"v_\mathrm{d}", "drift"), (V_THERMAL, r"v_\mathrm{th}", "random, classical"),
          (V_FERMI, r"v_\mathrm{F}", "random, quantum"), (2 / 3 * C_LIGHT, r"\approx 2c/3", "signal in a cable")]
assert abs(VD - 7.37e-5) < 0.01e-5 and abs(V_THERMAL - 1.15e5) < 0.01e5 and abs(V_FERMI - 1.57e6) < 0.01e6

ALT = ("A horizontal log scale of speed from 10 to the minus 5 to 10 to the 9 metres per second. Four marks: the "
       "drift speed of the electrons, about 7 times 10 to the minus 5; the speed of their random motion from "
       "classical physics, about 1 times 10 to the 5; the Fermi speed from quantum physics, about 1.6 times 10 to "
       "the 6; and the speed of a signal along a cable, about 2 times 10 to the 8. The drift is more than 10 "
       "billion times slower than the random motion.")


@figure("e1-06-speeds", size=(FULL, 1.3), alt=ALT)
def speeds(c):
    f = ph.Frame(c, (-5, 9), (0, 1), box=(0, 0, 12, 1))
    c.path([f(-5, 0), f(9, 0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    log_axis(c, f, "x", -5, 9, 0, every=2)
    c.label(f(9, 0) + (0.3, 0), r"v\ (\mathrm{m/s})", pos="right", gap=3)
    for k, (v, sym, name) in enumerate(SPEEDS):
        x = math.log10(v)
        y = 0.6 if k % 2 == 0 else 1.3
        c.path([f(x, 0), f(x, y)], color="muted", width=style.CTRL)
        c.point(f(x, 0), color="accent", r=2.2)
        c.label(f(x, y), sym, pos="above", gap=10)
        c.text(f(x, y), name, pos="above", size="footnotesize")
    c.arrow(f(math.log10(VD), -0.55), f(math.log10(V_FERMI), -0.55), color="accent", width=style.CTRL, both=True)
    c.label(f((math.log10(VD) + math.log10(V_FERMI)) / 2, -0.55), r"\text{factor } 2 \times 10^{10}", pos="below",
            size="footnotesize")
