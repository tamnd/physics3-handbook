"""E2, Chapter 8, fig:dig-inverters. (a) An inverter of one n-channel MOSFET, a 2N7000, with a resistor of 10 kohm
from 5 V: a low output draws 5 V / 10 kohm = 0.5 mA. (b) The CMOS inverter: a p-channel MOSFET from the supply and an
n-channel MOSFET to the ground, their gates joined at the input and their drains at the output.
"""

from _e2_01 import ground, terminal
from _e2_04 import nmos
from _e2_08 import V_CC, fet

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert abs(V_CC / 10e3 - 0.5e-3) < 1e-12

ALT = ("Two circuits. In the first a resistor of 10 kilohms runs from a supply of 5 volts at the top down to the drain "
       "of an n-channel MOSFET, whose source goes to the ground. The input comes in from the left to the gate, and "
       "the output leaves on the right from the point between the resistor and the drain. In the second a p-channel "
       "MOSFET at the top has its source at the supply of 5 volts, and an n-channel MOSFET below it has its source at "
       "the ground. Their drains are joined in the middle, where the output leaves on the right, and their gates are "
       "joined on the left, where the input comes in.")


@figure("e2-08-inverters", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def inverters(a, b):
    q = nmos(a, (1.0, 0.6), s=0.6, names=False)
    xd = q["D"][0]
    ph.wire(a, [q["G"], (0.4, q["G"][1])])
    terminal(a, (0.4, q["G"][1]), r"v_\mathrm{in}", pos="left")
    ph.wire(a, [q["D"], (xd, 1.25)])
    ph.junction(a, (xd, 1.25))
    ph.resistor(a, (xd, 1.25), (xd, 1.95), r"10\ \mathrm{k}\Omega", size=0.45, side=-1)
    terminal(a, (xd, 2.05), r"5\ \mathrm{V}", pos="above")
    ph.wire(a, [(xd, 1.95), (xd, 2.05)])
    ph.wire(a, [(xd, 1.25), (1.75, 1.25)])
    terminal(a, (1.75, 1.25), r"v_\mathrm{out}", pos="right")
    ph.wire(a, [q["S"], (xd, 0.05)])
    ground(a, (xd, 0.05))
    a.caption = "one n-channel MOSFET"
    up = fet(b, (1.0, 1.6), s=0.6, p=True)
    dn = fet(b, (1.0, 0.6), s=0.6, p=False)
    xd = up["D"][0]
    ph.wire(b, [up["S"], (xd, 2.05)])
    terminal(b, (xd, 2.05), r"5\ \mathrm{V}", pos="above")
    ph.wire(b, [up["D"], dn["D"]])
    ph.junction(b, (xd, 1.1))
    ph.wire(b, [(xd, 1.1), (1.75, 1.1)])
    terminal(b, (1.75, 1.1), r"v_\mathrm{out}", pos="right")
    ph.wire(b, [dn["S"], (xd, 0.05)])
    ground(b, (xd, 0.05))
    xg = 0.4
    ph.wire(b, [up["G"], (xg, up["G"][1]), (xg, dn["G"][1]), dn["G"]])
    ph.junction(b, (xg, 1.1))
    ph.wire(b, [(xg, 1.1), (0.15, 1.1)])
    terminal(b, (0.15, 1.1), r"v_\mathrm{in}", pos="left")
    b.text((1.45, 1.75), "p-channel", pos="right", size="footnotesize", color="muted")
    b.text((1.45, 0.45), "n-channel", pos="right", size="footnotesize", color="muted")
    b.caption = "CMOS"
