"""E2, Chapter 7, fig:nse-amp-model. (a) The noise model of an amplifier: a source R_s with its Johnson noise
4 k_B T R_s, the voltage noise e_n in series with the input, the current noise i_n from the input to ground, and a
noiseless amplifier. (b) The non-inverting stage of the labs, as fig:opa-noninverting, with R_f = 100 kohm and
R_g = 1 kohm: for the noise the pair acts as R_f R_g / (R_f + R_g) = 990 ohm in series with the input, which adds
4.0 nV/sqrt Hz at 293.15 K.
"""

import math

from _e2_01 import ground, terminal
from _e2_05 import opamp
from _e2_07 import amplifier, johnson, noise_source

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

RF, RG = 100e3, 1e3
RP = RF * RG / (RF + RG)
assert abs(RP - 990.1) < 0.1 and abs(math.sqrt(johnson(RP)) - 4.00e-9) < 0.01e-9

ALT = ("Two circuits. In the first, a noise source marked 4 k B T R s and a resistor R s stand in series from the "
       "ground up to a wire. The wire passes a second noise source in series, marked e n, and reaches a node. From "
       "the node a noise current source with an arrow, marked i n, goes down to the ground, and the wire goes on to "
       "the input of an amplifier marked noiseless. In the second, the input goes to the plus input of an op-amp. "
       "A resistor R f of 100 kilohms runs from the output back to the minus input, and a resistor R g of 1 "
       "kilohm goes from there to the ground. A note reads: R f parallel R g equals 990 ohms.")


@figure("e2-07-amp-model", size=(FULL, 2.1), panels=2, ratios=(1.15, 1.0), alt=ALT)
def amp_model(a, b):
    y = 1.3
    ground(a, (0, 0))
    noise_source(a, (0, 0), (0, 0.6), r"4k_\mathrm{B}TR_\mathrm{s}", r=0.18)
    ph.resistor(a, (0, 0.6), (0, y), r"R_\mathrm{s}", size=0.4, side=1)
    ph.wire(a, [(0, y), (0.3, y)])
    noise_source(a, (0.3, y), (0.9, y), r"e_\mathrm{n}", r=0.18)
    xn = 1.25
    ph.wire(a, [(0.9, y), (xn, y)])
    ph.junction(a, (xn, y))
    noise_source(a, (xn, y), (xn, 0.25), r"i_\mathrm{n}", r=0.18, current=True)
    ground(a, (xn, 0.25))
    ph.wire(a, [(xn, y), (1.6, y)])
    _, out = amplifier(a, (1.6, y), s=0.7)
    ph.wire(a, [out, (2.45, y)])
    terminal(a, (2.45, y))
    a.text((1.88, y + 0.5), "noiseless", pos="center", size="scriptsize", color="muted")
    a.caption = "the noise model"
    p = opamp(b, (0.9, 1.1), minus_top=False)
    terminal(b, (0.25, p["+"][1]), r"v_\mathrm{in}", pos="left")
    ph.wire(b, [(0.25, p["+"][1]), p["+"]])
    xj, yj = 0.55, 0.35
    ph.wire(b, [p["-"], (xj, p["-"][1]), (xj, yj)])
    ph.junction(b, (xj, yj))
    ph.wire(b, [(xj, yj), (0.8, yj)])
    ph.resistor(b, (0.8, yj), (1.7, yj), r"R_\mathrm{f} = 100\ \mathrm{k}\Omega", size=0.55, side=-1)
    xo = 1.95
    ph.wire(b, [(1.7, yj), (xo, yj), (xo, 1.1)])
    ph.wire(b, [p["out"], (2.3, 1.1)])
    ph.junction(b, (xo, 1.1))
    terminal(b, (2.3, 1.1), r"v_\mathrm{out}", pos="right")
    ph.resistor(b, (xj, yj), (xj, -0.3), r"R_\mathrm{g} = 1\ \mathrm{k}\Omega", size=0.45, side=-1)
    ground(b, (xj, -0.3))
    b.label((1.05, -0.2), r"R_\mathrm{f} \parallel R_\mathrm{g} = 990\ \Omega", pos="right", size="footnotesize")
    b.caption = "a stage of gain 101"
