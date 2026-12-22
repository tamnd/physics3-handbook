"""E1, Chapter 6, fig:cur-rc-lab. The circuit of Lab lab:cur-rc-discharge.

Pin 7 of the board gives 5 V or 0. Through R = 10 kOhm it charges or discharges C = 100 uF, whose negative lead (the
stripe) goes to GND. The analog input A0 reads the voltage of the capacitor.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A circuit. On the left is a box for the microcontroller board, with three pins on its right edge: A0 at "
       "the top, 7 in the middle and GND at the bottom. A resistor R of 10 kilohms goes from pin 7 to a junction. "
       "From the junction a capacitor C of 100 microfarads goes down to a wire back to GND; its plus lead is at "
       "the top, and its lower lead, the negative one, is marked by the stripe. A wire from the junction goes up "
       "and back to A0, which reads the voltage of the capacitor.")


@figure("e1-06-rc-lab", size=(WIDE, 2.0), alt=ALT)
def rc_lab(c):
    c.path([(-1.5, -0.2), (0, -0.2), (0, 2.5), (-1.5, 2.5)], color="ink", width=style.CTRL, closed=True)
    c.text((-0.75, 1.35), "board", pos="center", size="footnotesize")
    for y, name in ((2.2, r"\mathrm{A0}"), (1.4, "7"), (0.2, r"\mathrm{GND}")):
        c.point((0, y), r=1.8)
        c.label((0, y), name, pos="left", size="footnotesize")
    ph.wire(c, [(0, 2.2), (2.2, 2.2), (2.2, 1.4)])
    ph.resistor(c, (0, 1.4), (2.2, 1.4), r"R = 10\ \text{kΩ}", size=0.8, side=-1)
    ph.junction(c, (2.2, 1.4))
    ph.capacitor(c, (2.2, 1.4), (2.2, 0.2), r"C = 100\ \text{µF}", size=0.16, plate=0.22, side=1)
    ph.wire(c, [(2.2, 0.2), (0, 0.2)])
    c.label((2.02, 0.92), "+", pos="left", size="footnotesize")
    c.text((2.6, 0.55), "stripe", pos="right", size="footnotesize", color="muted")
    c.path([(2.6, 0.55), (2.32, 0.72)], color="muted", width=style.CONSTR, arrow="->")
