"""E2, Chapter 5, fig:opa-difference. The difference amplifier: v_1 drives the inverting input through R_1 with R_2 for
feedback, and v_2 reaches the non-inverting input through a divider of R_1 and R_2. With the two pairs equal the
output is (R_2 / R_1)(v_2 - v_1) (eq:opa-difference), and a voltage common to both inputs gives nothing.
"""

from _e2_01 import ground, terminal
from _e2_05 import opamp

from phb.figlib import figure
from phb.figlib import physics as ph


def out(v1: float, v2: float, r1: float, r2: float) -> float:
    """The output of the difference amplifier with ideal op-amp: v_+ = v2 r2/(r1 + r2), and v1 through r1, r2."""
    vp = v2 * r2 / (r1 + r2)
    return vp * (1 + r2 / r1) - v1 * r2 / r1


assert abs(out(1.0, 1.0, 10e3, 10e3)) < 1e-12 and abs(out(0.1, 0.3, 10e3, 100e3) - 2.0) < 1e-12

ALT = ("A circuit. The input v 1, on the left, goes through a resistor R 1 to the minus input of an op-amp, and a "
       "resistor R 2 runs from there over the top to the output, v out. The input v 2 goes through a second resistor "
       "R 1 to the plus input, and a second resistor R 2 goes from the plus input down to the ground.")


@figure("e2-05-difference", size=(4.25, 2.3), alt=ALT)
def difference(c):
    p = opamp(c, (2.2, 1.0))
    ym, yp = p["-"][1], p["+"][1]
    terminal(c, (0.1, ym), "v_1", pos="left")
    ph.wire(c, [(0.1, ym), (0.3, ym)])
    ph.resistor(c, (0.3, ym), (1.1, ym), "R_1", size=0.55, side=1)
    xn = 1.5
    ph.wire(c, [(1.1, ym), p["-"]])
    ph.junction(c, (xn, ym))
    yf, xo = 1.9, 3.3
    ph.wire(c, [(xn, ym), (xn, yf), (1.85, yf)])
    ph.resistor(c, (1.85, yf), (2.95, yf), "R_2", size=0.55, side=1)
    ph.wire(c, [(2.95, yf), (xo, yf), (xo, 1.0)])
    ph.wire(c, [p["out"], (3.65, 1.0)])
    ph.junction(c, (xo, 1.0))
    terminal(c, (3.65, 1.0), r"v_\mathrm{out}", pos="right")
    terminal(c, (0.1, yp), "v_2", pos="left")
    ph.wire(c, [(0.1, yp), (0.3, yp)])
    ph.resistor(c, (0.3, yp), (1.1, yp), "R_1", size=0.55, side=-1)
    xp = 1.75
    ph.wire(c, [(1.1, yp), p["+"]])
    ph.junction(c, (xp, yp))
    ph.resistor(c, (xp, yp), (xp, 0.1), "R_2", size=0.45, side=1)
    ground(c, (xp, 0.1))
