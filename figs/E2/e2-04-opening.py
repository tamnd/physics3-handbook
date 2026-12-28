"""E2, Chapter 4, fig:trn-opening. A pin of an Arduino board switches a relay through a 2N3904, and the relay switches
a pump.

The pin gives at least 4.1 V and at most 5.0 V; through 470 ohm and a V_BE of 0.65 to 0.95 V it drives 6.7 to 9.3 mA
into the base, about 7 mA. The coil of the relay, 70 ohm on 5 V, takes (5.0 - 0.2)/70 = 69 mA, and a 1N4148 across
it gives its current a path when the transistor turns off. The contacts of the relay switch a pump of 12 V and 2 A.
"""

from _e2_01 import black_box, diode, ground
from _e2_04 import R_BASE, R_COIL, V_BE_SAT, V_CC, V_CE_SAT, V_OH_MIN, V_PIN, npn

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

I_B_LO, I_B_HI = (V_OH_MIN - V_BE_SAT) / R_BASE, (V_PIN - 0.65) / R_BASE
I_COIL = (V_CC - V_CE_SAT) / R_COIL
assert 6.6e-3 < I_B_LO < I_B_HI < 9.3e-3 and abs(I_COIL - 0.0686) < 0.0001

ALT = ("A circuit in two loops. On the left, a grey box marked Arduino has a pin, D7, that leads through a resistor "
       "of 470 ohms to the base of an npn transistor, with an arrow of 7 milliamperes. The emitter of the transistor "
       "goes down to the ground, and the box is grounded too. The collector goes up through the coil of a relay, "
       "70 ohms, to plus 5 volts, with an arrow of 69 milliamperes; a diode sits across the coil, pointing up "
       "towards plus 5 volts. A dashed line joins the coil to a switch in the second loop, on the right, where a "
       "battery of 12 volts drives a box marked pump, with an arrow of 2 amperes.")


@figure("e2-04-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    black_box(c, 0.0, 0.35, 0.8, 1.25)
    c.text((0.4, 0.95), "Arduino", pos="center", size="footnotesize")
    ph.wire(c, [(0.8, 0.8), (1.0, 0.8)])
    c.text((0.78, 0.8), "D7", pos="left", size="scriptsize")
    ph.resistor(c, (1.0, 0.8), (1.7, 0.8), r"470\ \Omega", size=0.5)
    ph.current(c, (1.0, 0.8), (1.7, 0.8), label=r"7\ \mathrm{mA}", side=-1, length=0.22, off=0.24)
    t = npn(c, (2.15, 0.8), s=0.6)
    ph.wire(c, [(1.7, 0.8), t["B"]])
    ph.wire(c, [t["E"], (t["E"][0], 0.0)])
    ph.wire(c, [(0.4, 0.35), (0.4, 0.0), (t["E"][0], 0.0)])
    ground(c, (1.4, 0.0))
    x = t["C"][0]
    ph.wire(c, [t["C"], (x, 1.35)])
    ph.inductor(c, (x, 1.35), (x, 2.0), None, size=0.6)
    c.text((x + 0.16, 1.9), "relay coil", pos="right", size="footnotesize")
    c.label((x + 0.16, 1.72), r"70\ \Omega", pos="right", size="footnotesize")
    ph.current(c, (x, 1.25), (x, 1.15), label=None, side=1, length=0.2, off=0.18)
    c.label((x + 0.2, 1.2), r"69\ \mathrm{mA}", pos="right", size="footnotesize", color="accent")
    ph.wire(c, [(x, 2.0), (x, 2.25)])
    ph.junction(c, (x, 1.28))
    ph.junction(c, (x, 2.12))
    ph.wire(c, [(x, 1.28), (2.0, 1.28), (2.0, 1.4)])
    diode(c, (2.0, 1.4), (2.0, 2.0), size=0.26)
    ph.wire(c, [(2.0, 2.0), (2.0, 2.12), (x, 2.12)])
    c.point((x, 2.25), None, hollow=True, r=2.0)
    c.label((x, 2.25), r"+5\ \mathrm{V}", pos="left", size="footnotesize")
    c.path([(x + 0.12, 1.55), (3.6, 1.55)], color="muted", width=0.6, dash="dashed")
    ph.wire(c, [(3.7, 0.5), (3.7, 1.25)])
    ph.switch(c, (3.7, 1.25), (3.7, 1.85), None, closed=True, size=0.5)
    ph.wire(c, [(3.7, 1.85), (3.7, 2.1), (4.95, 2.1), (4.95, 1.75)])
    ph.current(c, (3.7, 2.1), (4.95, 2.1), label=r"2\ \mathrm{A}", side=1, length=0.25)
    black_box(c, 4.5, 1.15, 5.4, 1.75, "pump")
    ph.wire(c, [(4.95, 1.15), (4.95, 0.5), (4.6, 0.5)])
    ph.battery(c, (4.6, 0.5), (4.1, 0.5), r"12\ \mathrm{V}", size=0.12, plate=0.22, side=-1)
    ph.wire(c, [(4.1, 0.5), (3.7, 0.5)])
