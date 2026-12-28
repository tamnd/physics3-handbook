"""E2, Chapter 4, fig:trn-lab-setup. The set-up of lab:trn-amp on the sound card.

The left output of the card drives a divider of 10 kohm and 220 ohm; its node A (212 ohm seen back from the stage) is
the input of the stage, read by the left input. The stage is that of fig:trn-amp with R_E split into 100 ohm left
unbypassed and 820 ohm bypassed by 22 uF, so that I_C = 0.947 mA. The output capacitor feeds a divider of two
10 kohm, and the right input reads its middle; with the 20 kohm of the card input the ratio is k = 0.40. A 9 V
battery feeds the stage, and its minus is the ground of the card.
"""

from _e2_01 import ground, terminal
from _e2_02 import ac_source
from _e2_04 import npn

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def par(*r: float) -> float:
    return 1 / sum(1 / x for x in r)


R_IN_CARD = 20e3
K = par(10e3, R_IN_CARD) / (10e3 + par(10e3, R_IN_CARD))
assert abs(K - 0.40) < 0.001 and abs(par(10e3, 220.0) - 215) < 1

ALT = ("A circuit on the sound card. On the left, the output of the card, drawn as a source of a sine, drives a "
       "resistor of 10 kilohms to a node A, and a resistor of 220 ohms goes from A down to the bottom wire; a terminal "
       "marked left input is joined to A. From A a capacitor of 10 microfarads, its plus side towards the base, "
       "leads to the base of an npn transistor 2N3904, held by a divider of 47 and 10 kilohms from the top rail. The "
       "collector hangs from the top rail through 4.7 kilohms. Under the emitter are 100 ohms, then 820 ohms with a "
       "capacitor of 22 microfarads beside them, down to the bottom wire. From the collector a capacitor of 10 "
       "microfarads leads to two resistors of 10 kilohms in series down to the bottom wire; a terminal marked right "
       "input is joined between them. On the far right, a 9 volt battery joins the bottom wire to the top rail, and "
       "the bottom wire, the minus of the battery, is marked card ground.")


@figure("e2-04-lab-setup", size=(FULL, 2.6), alt=ALT)
def lab_setup(c):
    top, base, cy = 2.6, 1.3, 1.85
    xs, xa, xd, xt = 0.0, 0.85, 1.6, 2.3
    t = npn(c, (xt, base), s=0.6)
    xc = t["C"][0]
    xo, xi, xb = xc + 1.0, xc + 1.35, xc + 2.3
    # the card output and the input divider
    ac_source(c, (xs, 0.0), (xs, base), None, side=1)
    c.text((xs - 0.3, base / 2), "output", pos="left", size="footnotesize")
    ph.wire(c, [(xs, base), (0.15, base)])
    ph.resistor(c, (0.15, base), (0.7, base), r"10\ \mathrm{k}\Omega", size=0.42, side=1)
    ph.wire(c, [(0.7, base), (0.95, base)])
    ph.junction(c, (xa, base))
    c.label((xa, base), "A", pos="below right", size="footnotesize", gap=2)
    ph.resistor(c, (xa, base), (xa, 0.0), r"220\ \Omega", size=0.5, side=-1)
    ph.wire(c, [(xa, base), (xa, base + 0.45)])
    terminal(c, (xa, base + 0.45))
    c.text((xa - 0.06, base + 0.45), "left input", pos="left", size="footnotesize")
    ph.capacitor(c, (0.95, base), (1.3, base), r"10\ \mu\mathrm{F}", side=1)
    c.label((1.25, base - 0.2), "+", pos="center", size="footnotesize")
    ph.wire(c, [(1.3, base), (xd, base)])
    # the divider of the base and the collector
    ph.wire(c, [(xd, top), (xb, top)])
    ph.resistor(c, (xd, top), (xd, base), r"47\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.resistor(c, (xd, base), (xd, 0.0), r"10\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.junction(c, (xd, base))
    ph.wire(c, [(xd, base), t["B"]])
    c.text((xt - 0.1, base - 0.36), "2N3904", pos="below", size="scriptsize", color="muted")
    ph.resistor(c, (xc, top), (xc, cy), r"4.7\ \mathrm{k}\Omega", size=0.42, side=-1)
    ph.wire(c, [(xc, cy), t["C"]])
    ph.junction(c, (xc, cy))
    # the emitter: 100 ohm, then 820 ohm with 22 uF across it
    ye = 0.55
    ph.resistor(c, t["E"], (xc, ye), r"100\ \Omega", size=0.26, side=1)
    ph.junction(c, (xc, ye))
    ph.wire(c, [(xc - 0.25, ye), (xc + 0.25, ye)])
    ph.resistor(c, (xc - 0.25, ye), (xc - 0.25, 0.0), r"820\ \Omega", size=0.34, side=-1)
    ph.capacitor(c, (xc + 0.25, ye), (xc + 0.25, 0.0), r"22\ \mu\mathrm{F}", side=1, size=0.12, plate=0.12)
    c.label((xc + 0.12, ye - 0.12), "+", pos="center", size="footnotesize")
    # the output capacitor, the divider of the right input and the battery
    ph.wire(c, [(xc, cy), (xc + 0.15, cy)])
    ph.capacitor(c, (xc + 0.15, cy), (xc + 0.55, cy), r"10\ \mu\mathrm{F}", side=1)
    c.label((xc + 0.2, cy - 0.2), "+", pos="center", size="footnotesize")
    ph.wire(c, [(xc + 0.55, cy), (xo, cy)])
    ym = cy / 2
    ph.resistor(c, (xo, cy), (xo, ym), r"10\ \mathrm{k}\Omega", size=0.42, side=1)
    ph.resistor(c, (xo, ym), (xo, 0.0), r"10\ \mathrm{k}\Omega", size=0.42, side=1)
    ph.junction(c, (xo, ym))
    ph.wire(c, [(xo, ym), (xi, ym)])
    terminal(c, (xi, ym))
    c.text((xi, ym), "right input", pos="right", size="footnotesize")
    ph.battery(c, (xb, 0.0), (xb, top), r"9\ \mathrm{V}", size=0.12, plate=0.22, side=-1)
    ph.wire(c, [(xs, 0.0), (xb, 0.0)])
    for x in (xa, xd, xc - 0.25, xc + 0.25, xo):
        ph.junction(c, (x, 0.0))
    ground(c, (xb - 0.35, 0.0))
    c.text((xb - 0.35, -0.3), "card ground", pos="below", size="footnotesize")
