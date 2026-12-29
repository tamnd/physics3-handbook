"""E2, Chapter 7, fig:nse-lab-setup. The apparatus of lab:nse-johnson-kb. (a) The resistor R under test, sealed in a
bag in a cup of water, at the non-inverting input (pin 3) of the first half of an OPA2134: R_f = 100 kohm and
R_g = 1 kohm give a gain of 101. The second half, 10 kohm and 1 kohm, adds a gain of 11, so 1111 in all. A capacitor
of 100 uF in series with each R_g makes the gain 1 for DC; its corner, 1/(2 pi 1 kohm 100 uF) = 1.6 Hz, lies far
below the band. A capacitor of 10 uF takes the output to the line input of the card. Below, the 9 V battery split
into +4.5 V and -4.5 V by two resistors of 10 kohm, each with 100 uF across it; the middle is the ground. A small
+ marks the positive side of each electrolytic capacitor. (b) The calibration: the output of the card drives the
input through a divider of 100 kohm and 100 ohm, and the meter reads the output of the card.
"""

import math

from _e2_01 import ground, terminal
from _e2_02 import ac_source
from _e2_05 import opamp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G1, G2 = 1 + 100e3 / 1e3, 1 + 10e3 / 1e3
assert G1 * G2 == 1111
assert abs(1 / (2 * math.pi * 1e3 * 100e-6) - 1.6) < 0.01
assert abs(0.3012 * 100.2 / (99.7e3 + 100.2) - 302.4e-6) < 0.05e-6

ALT = ("Two circuits. (a) A resistor R, in a dashed box marked in water, goes from the ground up to the plus input of "
       "a first op-amp. A resistor of 100 kilohms runs from its output back to its minus input, and a resistor of "
       "1 kilohm in series with a capacitor of 100 microfarads goes from there to the ground. The output goes to the "
       "plus input of a second op-amp, with 10 kilohms in its feedback and 1 kilohm with 100 microfarads to the "
       "ground. Its output passes a capacitor of 10 microfarads to a terminal marked card. Below, a 9 volt battery "
       "feeds two resistors of 10 kilohms in series, each with a capacitor of 100 microfarads across it; the top "
       "is marked plus 4.5 volts, the bottom minus 4.5 volts, and the middle goes to the ground. (b) A sine source "
       "marked card out drives a resistor of 100 kilohms and then a resistor of 100 ohms to the ground. The node "
       "between them goes to a terminal marked to input, about 0.3 millivolts. A voltmeter stands across the "
       "source.")

FS = "footnotesize"


def plus(c, p):
    """A small + beside the positive plate of an electrolytic capacitor."""
    c.label(p, "+", pos="center", size="scriptsize")


def stage(c, x, y, rf: str, xj: float, yj: float, xo: float):
    """A non-inverting stage: the op-amp with its + input on top, R_f from the output to the - input, and R_g in
    series with 100 uF from there to the ground. Gives back the op-amp leads."""
    p = opamp(c, (x, y), minus_top=False, supply=True)
    ph.wire(c, [p["-"], (xj, p["-"][1]), (xj, yj)])
    ph.junction(c, (xj, yj))
    ph.wire(c, [(xj, yj), (xj + 0.2, yj)])
    ph.resistor(c, (xj + 0.2, yj), (xo - 0.25, yj), rf, size=0.45, side=-1)
    ph.wire(c, [(xo - 0.25, yj), (xo, yj), (xo, y)])
    ph.junction(c, (xo, y))
    ph.wire(c, [(xj, yj), (xj, yj - 0.2)])
    ph.resistor(c, (xj, yj - 0.2), (xj, yj - 0.65), r"1\ \mathrm{k}\Omega", size=0.3, side=-1)
    ph.capacitor(c, (xj, yj - 0.65), (xj, yj - 1.0), r"100\ \mu\mathrm{F}", side=1)
    plus(c, (xj - 0.3, yj - 0.67))
    ground(c, (xj, yj - 1.0))
    c.label(p["top"], r"+4.5\ \mathrm{V}", pos="right", size="scriptsize", gap=2)
    c.label(p["bot"], r"-4.5\ \mathrm{V}", pos="right", size="scriptsize", gap=2)
    return p


@figure("e2-07-lab-setup", size=(FULL, 3.0), panels=2, share=False, ratios=(1.75, 1.0), alt=ALT)
def lab_setup(a, b):
    # the resistor in its cup
    y1 = 1.4
    p1 = stage(a, 0.7, y1, r"100\ \mathrm{k}\Omega", 0.45, 0.75, 1.8)
    yp = p1["+"][1]
    ph.wire(a, [(0.0, yp), p1["+"]])
    ph.resistor(a, (0.0, yp), (0.0, 0.85), "R", size=0.35, side=-1)
    ground(a, (0.0, 0.85))
    a.path([(-0.3, 1.0), (0.2, 1.0), (0.2, 1.45), (-0.3, 1.45)], color="muted", width=style.CTRL, dash="dashed",
           closed=True)
    a.text((-0.3, 1.22), "in water", pos="left", size="scriptsize", color="muted")
    # the second stage: its + input on the level of the first output
    p2 = stage(a, 2.5, 1.2, r"10\ \mathrm{k}\Omega", 2.2, 0.55, 3.65)
    ph.wire(a, [p1["out"], p2["+"]])
    # the coupling capacitor and the card
    ph.wire(a, [p2["out"], (3.8, 1.2)])
    ph.capacitor(a, (3.8, 1.2), (4.15, 1.2), r"10\ \mu\mathrm{F}", side=1)
    plus(a, (3.8, 0.98))
    ph.wire(a, [(4.15, 1.2), (4.35, 1.2)])
    terminal(a, (4.35, 1.2))
    a.text((4.35, 1.2), "card", pos="below", size="scriptsize")
    # the split supply
    yt, ym, yb = -0.95, -1.45, -1.95
    ph.battery(a, (0.0, yb), (0.0, yt), r"9\ \mathrm{V}", size=0.14, plate=0.24, side=1)
    ph.wire(a, [(0.0, yt), (3.0, yt)])
    ph.wire(a, [(0.0, yb), (3.0, yb)])
    xr, xc = 0.9, 1.9
    ph.resistor(a, (xr, yt), (xr, ym), r"10\ \mathrm{k}\Omega", size=0.3, side=1)
    ph.resistor(a, (xr, ym), (xr, yb), r"10\ \mathrm{k}\Omega", size=0.3, side=1)
    ph.capacitor(a, (xc, yt), (xc, ym), r"100\ \mu\mathrm{F}", side=1)
    ph.capacitor(a, (xc, ym), (xc, yb), r"100\ \mu\mathrm{F}", side=1)
    plus(a, (xc - 0.3, (yt + ym) / 2 + 0.17))
    plus(a, (xc - 0.3, (ym + yb) / 2 + 0.17))
    ph.wire(a, [(xr, ym), (3.0, ym)])
    for pt in ((xr, yt), (xr, ym), (xr, yb), (xc, yt), (xc, ym), (xc, yb)):
        ph.junction(a, pt)
    ground(a, (3.0, ym))
    terminal(a, (3.0, yt), r"+4.5\ \mathrm{V}", pos="right")
    terminal(a, (3.0, yb), r"-4.5\ \mathrm{V}", pos="right")
    a.caption = "the amplifier and its supply"

    # (b) the calibration divider
    yt, yb = 1.1, 0.2
    ac_source(b, (0.0, yb), (0.0, yt), None)
    b.text((0.0, yt), "card out", pos="above left", size="scriptsize")
    ph.wire(b, [(0.0, yt), (0.35, yt)])
    ph.resistor(b, (0.35, yt), (1.15, yt), r"100\ \mathrm{k}\Omega", size=0.45, side=1)
    xn = 1.4
    ph.wire(b, [(1.15, yt), (2.15, yt)])
    ph.junction(b, (xn, yt))
    ph.resistor(b, (xn, yt), (xn, yb), r"100\ \Omega", size=0.35, side=1)
    ph.wire(b, [(-0.6, yb), (xn, yb)])
    ground(b, (0.7, yb))
    terminal(b, (2.15, yt))
    b.text((2.15, yt), "to input", pos="above", size="scriptsize")
    b.label((2.15, yt), r"\approx 0.3\ \mathrm{mV}", pos="below", size="scriptsize")
    ph.wire(b, [(0.0, yt), (-0.6, yt)])
    ph.meter(b, (-0.6, yt), (-0.6, yb), "V", r=0.18)
    ph.junction(b, (0.0, yt))
    ph.junction(b, (0.0, yb))
    b.caption = "the calibration"
