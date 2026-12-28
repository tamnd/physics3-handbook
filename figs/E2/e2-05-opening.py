"""E2, Chapter 5, fig:opa-opening. One chip, two amplifiers. (a) The MCP6002 in its case of eight pins, seen from
above with the notch at the top: pins 1 to 4 down the left, 5 to 8 up the right; amplifier A on pins 1, 2, 3 and B on
5, 6, 7, sharing the supply pins 8 (V_DD) and 4 (V_SS) [microchip2020mcp6002]. (b) Half of it as a light meter: a BPW34
in dim light gives 1.5 uA, which flows on through 1 Mohm, and the output rises to 1.5 V at the input A0 of the board.
"""

from _e2_01 import black_box, diode, ground
from _e2_05 import PART, opamp

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

I_PH, R_F = 1.5e-6, 1e6
assert abs(I_PH * R_F - 1.5) < 1e-12

PINS = (r"\mathrm{OUT\,A}", r"\mathrm{IN\,A}-", r"\mathrm{IN\,A}+", r"V_\mathrm{SS}",
        r"\mathrm{IN\,B}+", r"\mathrm{IN\,B}-", r"\mathrm{OUT\,B}", r"V_\mathrm{DD}")

ALT = ("Two drawings. The first is the top of a chip in a case of eight pins, with a notch at the top edge. Down the "
       "left side are pins 1 to 4: OUT A, IN A minus, IN A plus and V SS. Up the right side are pins 5 to 8: IN B "
       "plus, IN B minus, OUT B and V DD. The second is a circuit. A photodiode, BPW34, with light falling on it, "
       "has its anode at the ground and its cathode at the minus input of an op-amp, whose plus input is grounded. "
       "A resistor of 1 megaohm runs from the minus input over the top to the output. An arrow of 1.5 microamperes "
       "runs along it towards the diode. The output, marked 1.5 volts, goes to the input A0 of a box marked "
       "Arduino.")


@figure("e2-05-opening", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.4), alt=ALT)
def opening(a, b):
    x0, x1, y0, y1 = 0.55, 1.55, 0.0, 1.7
    xm = (x0 + x1) / 2
    a.path([(xm - 0.12, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (xm + 0.12, y1)], color="ink", width=PART)
    a.arc((xm, y1), 0.12, 180, 360, color="ink", width=PART)
    a.text((xm, 0.85), "MCP6002", pos="center", size="footnotesize")
    for k in range(4):
        y = y1 - 0.25 - 0.4 * k
        for x, xe, n, pos, d in ((x0, x0 - 0.15, k + 1, "left", 1), (x1, x1 + 0.15, 8 - k, "right", -1)):
            a.path([(x, y - 0.06), (xe, y - 0.06), (xe, y + 0.06), (x, y + 0.06)], color="ink", width=PART)
            a.label((x + d * 0.04, y), str(n), pos="right" if d > 0 else "left", size="footnotesize", gap=1)
            a.label((xe, y), PINS[n - 1], pos=pos, size="footnotesize", gap=3)
    a.caption = "the chip, from above"
    # half of the chip as a light meter
    p = opamp(b, (1.2, 0.85))
    ym, yp = p["-"][1], p["+"][1]
    xd, xn = 0.25, 0.75
    diode(b, (xd, 0.0), (xd, 0.75), r"\mathrm{BPW34}", light=True, size=0.3, side=-1)
    ph.wire(b, [(xd, 0.75), (xd, ym), p["-"]])
    ph.junction(b, (xn, ym))
    yf, xo = 1.65, 2.15
    ph.wire(b, [(xn, ym), (xn, yf), (1.05, yf)])
    ph.resistor(b, (1.05, yf), (1.95, yf), r"1\ \mathrm{M}\Omega", size=0.55, side=1)
    ph.current(b, (1.95, yf), (1.05, yf), r"1.5\ \mu\mathrm{A}", side=1, length=0.3, off=0.2)
    ph.wire(b, [(1.95, yf), (xo, yf), (xo, 0.85)])
    ph.junction(b, (xo, 0.85))
    ph.wire(b, [p["out"], (2.5, 0.85)])
    b.label((2.33, 0.85), r"1.5\ \mathrm{V}", pos="below", size="footnotesize", color="accent", gap=3)
    ph.wire(b, [p["+"], (p["+"][0], 0.0)])
    ph.wire(b, [(xd, 0.0), (2.85, 0.0), (2.85, 0.45)])
    ph.junction(b, (p["+"][0], 0.0))
    ground(b, (1.6, 0.0))
    black_box(b, 2.5, 0.45, 3.2, 1.4)
    b.text((2.85, 1.15), "Arduino", pos="center", size="footnotesize")
    b.label((2.54, 0.85), r"\mathrm{A0}", pos="right", size="footnotesize", gap=1)
    b.caption = "a light meter"
