"""F4, Chapter 3, fig:ftr-two-slits. The pattern of two slits.

Two slits of width d = 0.10 mm with centres s = 0.50 mm apart; lambda = 650 nm, L = 2.5 m. (a) The aperture a(x)
against x in mm from -0.6 to 0.6. (b) I/I_0 = sinc^2(pi d y/(lambda L)) cos^2(pi s y/(lambda L)) (accent) under the
envelope sinc^2 (dashed), against y in mm from -20 to 20. The fringes are lambda L/s = 3.25 mm apart, the envelope
has its first zeros at lambda L/d = 16.25 mm (asserted), where the fringes of order +-5 fall (dots).
"""

import math

import numpy as np
from _f4_03 import sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D, S, LAM, L = 0.10e-3, 0.50e-3, 650e-9, 2.5
FR, ZE = 1e3 * LAM * L / S, 1e3 * LAM * L / D
assert abs(FR - 3.25) < 1e-12 and abs(ZE - 16.25) < 1e-12 and abs(5 * FR - ZE) < 1e-12
Y = np.linspace(-20, 20, 4001)
ENV = sinc(math.pi * D * Y * 1e-3 / (LAM * L)) ** 2
I = ENV * np.cos(math.pi * S * Y * 1e-3 / (LAM * L)) ** 2

ALT = ("(a) A graph of the aperture against the place from minus 0.6 to 0.6 millimetres: two boxes of height 1 and "
       "width 0.1 millimetres, centred at minus 0.25 and 0.25. (b) A graph of the light on the wall from minus 20 to "
       "20 millimetres: a dashed bell with zeros at minus and plus 16 millimetres, and under it a coloured row of "
       "narrow fringes about 3 millimetres apart, whose peaks touch the dashed bell; dots mark where the fifth "
       "fringes would fall, on the zeros of the bell.")


@figure("f4-03-two-slits", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.6), share=False, alt=ALT)
def two_slits(a, b):
    f = ph.Frame(a, (-0.6, 0.6), (0, 1.2), box=(0, 0, 1.8, 1.6))
    f.axes("x", "a", "mm", "", xticks=[-0.5, -0.25, 0, 0.25, 0.5], yticks=[0, 1], grid=False)
    xs, ys = [-0.6], [0.0]
    for c0 in (-0.25, 0.25):
        xs += [c0 - 0.05, c0 - 0.05, c0 + 0.05, c0 + 0.05]
        ys += [0.0, 1.0, 1.0, 0.0]
    xs.append(0.6)
    ys.append(0.0)
    f.curve((np.array(xs), np.array(ys)), color="accent", width=style.CURVE)
    a.caption = "the aperture"

    g = ph.Frame(b, (-20, 20), (0, 1.1), box=(0, 0, 3.1, 1.6))
    g.axes("y", "I/I_0", "mm", "", xticks=[-16.25, -10, 0, 10, 16.25], yticks=[0, 0.5, 1],
           xticklabels=["-16.25", "-10", "0", "10", "16.25"], grid=False)
    g.curve((Y, ENV), color="ink", width=style.CTRL, dash="dashed")
    g.curve((Y, I), color="accent", width=style.CURVE)
    for s in (-1, 1):
        g.point(s * ZE, 0.0, r=1.8)
    b.caption = "on the wall"
