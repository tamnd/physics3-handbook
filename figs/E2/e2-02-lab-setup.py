"""E2, Chapter 2, fig:sig-lab-setup. The two filters of lab:sig-bode on the sound card.

(a) The low-pass: the output of the card drives 1.0 kohm and 100 nF; the left input reads the input of the filter,
the right input the voltage of the capacitor. (b) The band-pass: the output drives the coil of 10 mH (with its own
resistance R_L), the capacitor of 100 nF and the resistor of 100 ohm to ground; the right input reads the resistor.
"""

from _e2_01 import ground, terminal
from _e2_02 import ac_source

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("Two circuits on the sound card. In the first, the output of the card, drawn as a source of a sine, drives a "
       "resistor of 1.0 kilohm along the top and a capacitor of 100 nanofarads down to ground. A terminal marked left "
       "input is joined to the top wire before the resistor, and a terminal marked right input to the joint of the "
       "resistor and the capacitor. In the second, the output drives a coil of 10 millihenries with its resistance R "
       "L, then a capacitor of 100 nanofarads along the top, and a resistor of 100 ohms down to ground. The left input "
       "is joined before the coil and the right input to the top of the resistor.")


def card_out(c, top):
    ac_source(c, (0, 0), (0, top), None, side=1)
    c.text((-0.3, top / 2), "output", pos="left", size="footnotesize")
    ph.wire(c, [(0, top), (0.45, top)])
    ph.junction(c, (0.3, top))
    ph.wire(c, [(0.3, top), (0.3, top + 0.35)])
    terminal(c, (0.3, top + 0.35))
    c.text((0.3, top + 0.35), "left input", pos="above", size="footnotesize")


@figure("e2-02-lab-setup", size=(WIDE, 2.0), panels=2, alt=ALT)
def lab_setup(a, b):
    top = 1.1
    card_out(a, top)
    ph.resistor(a, (0.45, top), (1.25, top), r"1.0\ \mathrm{k\Omega}", size=0.5)
    ph.wire(a, [(1.25, top), (1.9, top)])
    ph.junction(a, (1.6, top))
    ph.capacitor(a, (1.6, top), (1.6, 0), r"100\ \mathrm{nF}", side=-1)
    ph.junction(a, (1.6, 0))
    ph.wire(a, [(0, 0), (1.9, 0)])
    terminal(a, (1.9, top))
    a.text((1.9, top), "right input", pos="right", size="footnotesize")
    ground(a, (0.8, 0))
    a.caption = "low-pass"
    card_out(b, top)
    ph.inductor(b, (0.45, top), (1.05, top), r"10\ \mathrm{mH},\ R_L", size=0.45, loops=4)
    ph.wire(b, [(1.05, top), (1.15, top)])
    ph.capacitor(b, (1.15, top), (1.55, top), r"100\ \mathrm{nF}")
    ph.wire(b, [(1.55, top), (2.1, top)])
    ph.junction(b, (1.8, top))
    ph.resistor(b, (1.8, top), (1.8, 0), r"100\ \Omega", size=0.5, side=-1)
    ph.junction(b, (1.8, 0))
    ph.wire(b, [(0, 0), (2.1, 0)])
    terminal(b, (2.1, top))
    b.text((2.1, top), "right input", pos="right", size="footnotesize")
    ground(b, (0.8, 0))
    b.caption = "band-pass"
