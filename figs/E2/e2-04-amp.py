"""E2, Chapter 4, fig:trn-amp. The stage of fig:trn-bias made into an amplifier: a source couples into the base
through 10 uF, the collector couples out to a load of 10 kohm through 10 uF, and 470 uF bypasses the emitter
resistor.

The corners of Example ex:trn-corners: the input capacitor works into R_1 || R_2 || r_pi = 2.87 kohm (5.5 Hz), the
output capacitor into 4.55 kohm and 10 kohm in series (1.1 Hz), and the bypass into R_E || 1/g_m = 28.5 ohm (12 Hz).
"""

import math

from _e2_01 import ground, terminal
from _e2_02 import ac_source
from _e2_04 import BETA, V_A, V_T, npn

from phb.figlib import figure
from phb.figlib import physics as ph

R1, R2, RC, RE, RL = 47e3, 10e3, 4.7e3, 1.0e3, 10e3
C_IN, C_OUT, C_E = 10e-6, 10e-6, 470e-6
IC, VCE = 0.877e-3, 4.0
GM = IC / V_T
R_PI, R_O = BETA / GM, (V_A + VCE) / IC


def par(*r: float) -> float:
    return 1 / sum(1 / x for x in r)


R_IN, R_OUT = par(R1, R2, R_PI), par(RC, R_O)
assert abs(R_IN - 2.87e3) < 0.01e3 and abs(R_OUT - 4.55e3) < 0.01e3
assert abs(GM * R_OUT - 155.2) < 0.2 and abs(GM * par(RC, R_O, RL) - 107) < 0.5
assert abs(1 / (2 * math.pi * R_IN * C_IN) - 5.5) < 0.05
assert abs(1 / (2 * math.pi * (R_OUT + RL) * C_OUT) - 1.1) < 0.02
assert abs(1 / (2 * math.pi * par(RE, 1 / GM) * C_E) - 11.9) < 0.1

ALT = ("A circuit. The stage of the previous figure, with three capacitors added. On the left, a source of a sine, "
       "marked v in, feeds the base through a capacitor of 10 microfarads. The divider of 47 and 10 kilohms still "
       "holds the base. The collector, under its resistor of 4.7 kilohms, feeds a capacitor of 10 microfarads to "
       "the right, which leads to a load of 10 kilohms to the ground; the voltage across the load is marked v out. "
       "A capacitor of 470 microfarads stands beside the emitter resistor of 1.0 kilohm, from the emitter to the "
       "ground. The top rail is at plus 9.0 volts.")


@figure("e2-04-amp", size=(4.4, 2.5), alt=ALT)
def amp(c):
    top, base = 2.25, 1.05
    xs, xd, xt = 0.1, 1.25, 2.05
    t = npn(c, (xt, base), s=0.6)
    xc = t["C"][0]
    xl = xc + 1.4
    ph.wire(c, [(xd, top), (xl, top)])
    terminal(c, (xl, top))
    c.label((xl, top), r"+9.0\ \mathrm{V}", pos="right", size="footnotesize")
    # the source and the input capacitor
    ac_source(c, (xs, 0.0), (xs, base), r"v_\mathrm{in}", side=1)
    ph.wire(c, [(xs, base), (0.45, base)])
    ph.capacitor(c, (0.45, base), (0.95, base), r"10\ \mu\mathrm{F}", side=1)
    ph.wire(c, [(0.95, base), (xd, base)])
    ph.resistor(c, (xd, top), (xd, base), r"47\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.resistor(c, (xd, base), (xd, 0.0), r"10\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.junction(c, (xd, base))
    ph.wire(c, [(xd, base), t["B"]])
    # the collector and the output capacitor
    ph.resistor(c, (xc, top), (xc, 1.62), r"4.7\ \mathrm{k}\Omega", size=0.42, side=-1)
    ph.wire(c, [(xc, 1.62), t["C"]])
    ph.junction(c, (xc, 1.62))
    ph.wire(c, [(xc, 1.62), (xc + 0.15, 1.62)])
    ph.capacitor(c, (xc + 0.15, 1.62), (xc + 0.6, 1.62), r"10\ \mu\mathrm{F}", side=1)
    ph.wire(c, [(xc + 0.6, 1.62), (xl, 1.62)])
    ph.junction(c, (xl - 0.45, 1.62))
    ph.resistor(c, (xl - 0.45, 1.62), (xl - 0.45, 0.0), r"10\ \mathrm{k}\Omega", size=0.5, side=-1)
    terminal(c, (xl, 1.62))
    terminal(c, (xl, 0.0))
    c.label((xl + 0.02, 0.81), r"v_\mathrm{out}", pos="center", size="footnotesize")
    c.label((xl + 0.02, 1.45), "+", pos="center", size="footnotesize")
    c.label((xl + 0.02, 0.17), "-", pos="center", size="footnotesize")
    # the emitter and its bypass
    xe = xc - 0.25
    ph.wire(c, [t["E"], (xc, 0.55)])
    ph.junction(c, (xc, 0.55))
    ph.wire(c, [(xe, 0.55), (xc + 0.25, 0.55)])
    ph.resistor(c, (xe, 0.55), (xe, 0.0), r"1.0\ \mathrm{k}\Omega", size=0.36, side=-1)
    ph.capacitor(c, (xc + 0.25, 0.55), (xc + 0.25, 0.0), r"470\ \mu\mathrm{F}", side=1, size=0.12, plate=0.12)
    ph.wire(c, [(xs, 0.0), (xl, 0.0)])
    for x in (xd, xe, xc + 0.25, xl - 0.45):
        ph.junction(c, (x, 0.0))
    ground(c, ((xs + xd) / 2, 0.0))
