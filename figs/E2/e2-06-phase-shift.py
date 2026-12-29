"""E2, Chapter 6, fig:fbk-phase-shift. The phase-shift oscillator of ex:fbk-phase-shift: three sections of C = 10 nF
in series and R = 10 kohm across, the third R into the inverting input, and an inverting amplifier with R_f = 29 R =
290 kohm. The ladder (_e2_06.ladder) gives -1/29 at f_0 = 1/(2 pi sqrt 6 R C) = 650 Hz.
"""

from _e2_01 import ground
from _e2_05 import opamp
from _e2_06 import F_PS, R_OSC, ladder

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

assert abs(F_PS - 650) < 0.5 and abs(ladder(F_PS) + 1 / 29) < 1e-9 and abs(29 * R_OSC - 290e3) < 1e-6

ALT = ("A circuit. From the output of an op-amp on the right a wire runs down, back to the left along the bottom and "
       "up into a chain of three capacitors C in series along the top. After the first and the second capacitor a "
       "resistor R goes down to the ground; after the third, a resistor R runs into the minus input of the op-amp. "
       "The plus input goes to the ground. A resistor R f equals 29 R runs over the top from the minus input to the "
       "output.")


@figure("e2-06-phase-shift", size=(WIDE, 2.1), alt=ALT)
def phase_shift(c):
    p = opamp(c, (3.6, 1.0))
    y = p["-"][1]
    ph.wire(c, [(0.0, y), (0.15, y)])
    for k, x in enumerate((0.15, 1.05, 1.95)):
        ph.capacitor(c, (x, y), (x + 0.4, y), "C", side=1)
        if k < 2:
            xr = x + 0.65
            ph.wire(c, [(x + 0.4, y), (x + 0.9, y)])
            ph.junction(c, (xr, y))
            ph.resistor(c, (xr, y), (xr, 0.4), "R", size=0.4, side=1)
            ground(c, (xr, 0.4))
    ph.wire(c, [(2.35, y), (2.5, y)])
    ph.resistor(c, (2.5, y), (3.15, y), "R", size=0.45, side=1)
    xn = 3.3
    ph.wire(c, [(3.15, y), p["-"]])
    ph.junction(c, (xn, y))
    ph.wire(c, [(xn, y), (xn, 1.9), (3.55, 1.9)])
    ph.resistor(c, (3.55, 1.9), (4.3, 1.9), r"R_\mathrm{f} = 29R", size=0.5, side=1)
    xo, xb = 4.6, 4.8
    ph.wire(c, [(4.3, 1.9), (xo, 1.9), (xo, 1.0)])
    ph.wire(c, [p["out"], (xb, 1.0), (xb, -0.3), (0.0, -0.3), (0.0, y)])
    ph.junction(c, (xo, 1.0))
    ph.wire(c, [p["+"], (xn, p["+"][1]), (xn, 0.5)])
    ground(c, (xn, 0.5))
    c.label((xb, 0.35), r"v_\mathrm{out}", pos="right", size="footnotesize")
