"""F3, Chapter 13, fig:sod-lab-setup. The two circuits of lab:sod-rc-rlc on an Arduino.

(a) The RC circuit: pin 8 of the board, a resistor of 10 kOhm and an electrolytic capacitor of 100 uF to GND, with a
wire from the top of the capacitor to the input A0. (b) The RLC circuit: pin 8, a resistor of 100 Ohm, a coil of
100 mH and a capacitor of 0.10 uF to GND, with two resistors of 47 kOhm in series across the capacitor and A0 at
their middle. The board is a box with its three pins A0, 8 and GND on its right side.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two circuit drawings, each with a box for the Arduino board on the left with three pins on its right side, "
       "marked A0, 8 and GND from the top. (a) From pin 8 a wire runs through a resistor marked 10 kilohm to a "
       "capacitor marked 100 microfarad that goes down to a wire back to GND; a wire from the top of the "
       "capacitor runs back to A0. (b) From pin 8 a wire runs through a resistor marked 100 ohm and a coil marked "
       "100 millihenry to a capacitor marked 0.10 microfarad that goes down to the GND wire. To the right, two "
       "resistors marked 47 kilohm in series also join the top of the capacitor to the GND wire, and a wire from "
       "the point between them runs over the top back to A0.")


def board(c, top: float):
    """The board from y = 0 to top, with its pins A0, 8 and GND; returns their points."""
    c.path([(-0.3, -0.15), (0.9, -0.15), (0.9, top + 0.15), (-0.3, top + 0.15)], color="ink", width=1.0, closed=True)
    c.text((0.2, top * 0.3), "Arduino", pos="center")
    pins = {"A0": (0.9, top), "8": (0.9, top * 0.6), "GND": (0.9, 0.0)}
    for name, p in pins.items():
        c.point(p, r=1.8)
        c.text((0.84, p[1]), name, pos="left")
    return pins


@figure("f3-13-lab-setup", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def lab_setup(a, b):
    p = board(a, 1.6)
    y8 = p["8"][1]
    ph.wire(a, [p["8"], (1.15, y8)])
    ph.resistor(a, (1.15, y8), (2.15, y8), label="10\\,\\mathrm{k}\\Omega", size=0.7)
    ph.wire(a, [(2.15, y8), (2.6, y8)])
    ph.capacitor(a, (2.6, y8), (2.6, 0.0), label="100\\,\\mu\\mathrm{F}", side=-1)
    ph.wire(a, [(2.6, 0.0), p["GND"]])
    ph.wire(a, [p["A0"], (2.6, 1.6), (2.6, y8)])
    ph.junction(a, (2.6, y8))
    a.caption = "RC"

    p = board(b, 1.9)
    y8 = p["8"][1]
    ph.wire(b, [p["8"], (1.1, y8)])
    ph.resistor(b, (1.1, y8), (1.9, y8), label="100\\,\\Omega", size=0.6)
    ph.inductor(b, (1.9, y8), (2.9, y8), label="100\\,\\mathrm{mH}", size=0.7)
    ph.wire(b, [(2.9, y8), (4.1, y8)])
    ph.junction(b, (3.2, y8))
    ph.capacitor(b, (3.2, y8), (3.2, 0.0), label="0.10\\,\\mu\\mathrm{F}", side=-1)
    ym = y8 / 2
    ph.resistor(b, (4.1, y8), (4.1, ym), label="47\\,\\mathrm{k}\\Omega", size=0.4)
    ph.resistor(b, (4.1, ym), (4.1, 0.0), label="47\\,\\mathrm{k}\\Omega", size=0.4)
    ph.junction(b, (4.1, ym))
    ph.wire(b, [(4.1, 0.0), p["GND"]])
    ph.junction(b, (3.2, 0.0))
    ph.wire(b, [(4.1, ym), (4.6, ym), (4.6, 1.9), p["A0"]])
    b.caption = "RLC"
