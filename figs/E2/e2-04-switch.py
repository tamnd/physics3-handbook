"""E2, Chapter 4, fig:trn-switch. The low-side switch of Example ex:trn-lamp: a pin of 0 or 5 V drives the base of a
2N3904 through 470 ohm, and the collector switches a lamp of LEDs rated 12 V and 60 mA to the ground.

With the pin high, the base takes 6.7 to 9.3 mA, at least nine times what 60 mA needs at a gain of 150, so the
transistor saturates and the lamp gets 12 V less about 0.2 V. With the pin low, no base current flows and the lamp
is dark.
"""

from _e2_01 import black_box, ground, terminal
from _e2_04 import R_BASE, V_BE_SAT, V_OH_MIN, V_PIN, npn

from phb.figlib import figure
from phb.figlib import physics as ph

I_B_LO, I_B_HI = (V_OH_MIN - V_BE_SAT) / R_BASE, (V_PIN - 0.65) / R_BASE
assert abs(I_B_LO - 6.7e-3) < 0.05e-3 and abs(I_B_HI - 9.3e-3) < 0.05e-3 and 60e-3 / I_B_LO < 9.0

ALT = ("A circuit. On the left, a terminal marked pin, 0 or 5 volts, leads through a resistor of 470 ohms to the "
       "base of an npn transistor, with an arrow I B. The emitter goes down to the ground. The collector goes up, "
       "with an arrow I C, into a box marked LED lamp, 12 volts, 60 milliamperes, whose top is joined to a terminal "
       "at plus 12 volts.")


@figure("e2-04-switch", size=(3.4, 2.1), alt=ALT)
def switch(c):
    terminal(c, (0.0, 0.8), None)
    c.text((-0.05, 0.95), "pin", pos="above", size="footnotesize")
    c.text((-0.05, 0.62), "0 or 5 V", pos="below", size="scriptsize")
    ph.wire(c, [(0.0, 0.8), (0.3, 0.8)])
    ph.resistor(c, (0.3, 0.8), (1.0, 0.8), r"470\ \Omega", size=0.5)
    t = npn(c, (1.45, 0.8), s=0.6)
    ph.wire(c, [(1.0, 0.8), t["B"]])
    ph.current(c, (0.3, 0.8), (1.0, 0.8), label=r"I_\mathrm{B}", side=-1, length=0.2, off=0.24)
    x = t["C"][0]
    ph.wire(c, [t["E"], (x, 0.15)])
    ground(c, (x, 0.15))
    ph.wire(c, [t["C"], (x, 1.3)])
    ph.current(c, (x, 1.3), t["C"], label=r"I_\mathrm{C}", side=1, length=0.12, off=0.12)
    black_box(c, x - 0.45, 1.3, x + 0.45, 1.75, "LED lamp")
    c.label((x + 0.5, 1.52), r"12\ \mathrm{V},\ 60\ \mathrm{mA}", pos="right", size="scriptsize")
    ph.wire(c, [(x, 1.75), (x, 1.95)])
    terminal(c, (x, 1.95), None)
    c.label((x, 1.95), r"+12\ \mathrm{V}", pos="left", size="footnotesize")
