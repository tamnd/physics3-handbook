"""E2, Chapter 6, fig:fbk-lab-setup. The circuit of lab:fbk-555: an NE555 on a 9 V battery, with a ceramic 100 nF
from pin 8 to the ground close to the chip and 10 nF from pin 5 to the ground; pin 4 tied to pin 8. R_A = 1.0 kohm
from the supply to pin 7, R_B = 6.8 kohm from pin 7 to pins 6 and 2, and C (10 nF, 100 nF or 1 uF) from there to the
ground. From pin 3 a divider of 10 kohm over 1.0 kohm feeds the sound input, and the meter, set to hertz, reads pin 3.
"""

from _e2_01 import ground, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

XL, XR, YB, YT = 1.4, 2.6, 0.55, 2.25        # the chip
YV = 2.95                                    # the supply rail
R_TOP, R_BOT, R_CARD = 10e3, 1.0e3, 20e3
assert abs(7.6 * (R_BOT * R_CARD / (R_BOT + R_CARD)) / (R_TOP + R_BOT * R_CARD / (R_BOT + R_CARD)) - 0.661) < 0.001

ALT = ("A circuit. A 9 volt battery on the left feeds a supply rail along the top. The 555 chip is a box with numbered "
       "pins. Pins 8 and 4 at the top go up to the rail, and a capacitor of 100 nanofarads goes from the rail to the "
       "ground beside the chip. On the left of the chip, a resistor R A of 1.0 kilohm comes down from the rail to "
       "pin 7, a resistor R B of 6.8 kilohms goes on down to pin 6, which is joined to pin 2, and a capacitor C goes "
       "from there to the ground. At the bottom, pin 1 goes to the ground and pin 5 goes to the ground through 10 "
       "nanofarads. From pin 3 on the right, a meter marked Hz goes down to the ground, and a resistor of 10 kilohms "
       "leads to a point from which a resistor of 1.0 kilohm goes to the ground and a wire goes to the sound input.")


@figure("e2-06-lab-setup", size=(FULL, 2.7), alt=ALT)
def lab_setup(c):
    c.path([(XL, YB), (XR, YB), (XR, YT), (XL, YT)], color="ink", width=0.9, closed=True)
    c.text(((XL + XR) / 2, (YB + YT) / 2), "NE555", pos="center", size="footnotesize")
    # the battery and the rail
    xbat = -0.5
    ph.battery(c, (xbat, 0.9), (xbat, 1.6), r"9\ \mathrm{V}", side=-1)
    ph.wire(c, [(xbat, 1.6), (xbat, YV), (3.1, YV)])
    ph.wire(c, [(xbat, 0.9), (xbat, 0.5)])
    ground(c, (xbat, 0.5))
    x8, x4 = 1.7, 2.3
    ph.wire(c, [(x8, YT), (x8, YV)])
    ph.wire(c, [(x4, YT), (x4, YV)])
    for x in (x8, x4):
        ph.junction(c, (x, YV))
    # the bypass capacitor beside the chip
    xby = 3.1
    ph.capacitor(c, (xby, YV), (xby, 2.45), r"100\ \mathrm{nF}", side=1, size=0.1, plate=0.13)
    ground(c, (xby, 2.45))
    # R_A, R_B and C on the left
    xa, xn = 0.45, 1.0
    y7, y6, y2 = 1.95, 1.4, 0.85
    ph.junction(c, (xa, YV))
    ph.resistor(c, (xa, YV), (xa, y7), r"1.0\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.wire(c, [(xa, y7), (XL, y7)])
    ph.junction(c, (xa, y7))
    ph.resistor(c, (xa, y7), (xa, y6), r"6.8\ \mathrm{k}\Omega", size=0.35, side=-1)
    ph.wire(c, [(xa, y6), (XL, y6)])
    ph.wire(c, [(xn, y6), (xn, y2), (XL, y2)])
    for p in ((xa, y6), (xn, y6)):
        ph.junction(c, p)
    ph.capacitor(c, (xa, y6), (xa, 0.75), "C", side=-1, size=0.12, plate=0.16)
    ground(c, (xa, 0.75))
    # the names beside their zigzags, on the side away from the values (half-width 0.24 * size)
    c.label((xa + 0.24 * 0.5 + 0.05, (YV + y7) / 2), r"R_\mathrm{A}", pos="right", gap=1)
    c.label((xa + 0.24 * 0.35 + 0.05, (y7 + y6) / 2), r"R_\mathrm{B}", pos="right", gap=1)
    # pins 1 and 5 at the bottom
    x1, x5 = 1.7, 2.3
    ph.wire(c, [(x1, YB), (x1, 0.3)])
    ground(c, (x1, 0.3))
    ph.capacitor(c, (x5, YB), (x5, 0.1), r"10\ \mathrm{nF}", side=-1, size=0.1, plate=0.13)
    ground(c, (x5, 0.1))
    # the output, the meter and the divider
    yo, xm, xd = 1.4, 3.0, 4.15
    ph.wire(c, [(XR, yo), (3.35, yo)])
    ph.junction(c, (xm, yo))
    ph.meter(c, (xm, yo), (xm, 0.45), kind="Hz", side=-1)
    ground(c, (xm, 0.45))
    ph.resistor(c, (3.35, yo), (3.95, yo), r"10\ \mathrm{k}\Omega", size=0.45, side=1)
    ph.wire(c, [(3.95, yo), (4.55, yo)])
    ph.junction(c, (xd, yo))
    ph.resistor(c, (xd, yo), (xd, 0.55), r"1.0\ \mathrm{k}\Omega", size=0.4, side=1)
    ground(c, (xd, 0.55))
    terminal(c, (4.55, yo))
    c.text((4.55, yo), "sound input", pos="above", size="footnotesize", gap=5)
    # the pin numbers
    for p, n, pos in (((x8, YT), "8", "above left"), ((x4, YT), "4", "above right"), ((XL, y7), "7", "above left"),
                      ((XL, y6), "6", "above left"), ((XL, y2), "2", "above left"), ((x1, YB), "1", "below left"),
                      ((x5, YB), "5", "below left"), ((XR, yo), "3", "above right")):
        c.label(p, n, pos=pos, size="scriptsize", gap=1.5, color="muted")
