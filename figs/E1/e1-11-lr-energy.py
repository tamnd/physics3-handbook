"""E1, Chapter 11, fig:lac-lr-energy. Where the work of the battery goes while the current of an LR circuit rises, in
units of E I_f: the battery gives E I = 1 - exp(-x), the resistor takes I^2 R = (1 - exp(-x))^2, and the coil takes the
rest, L I dI/dt = exp(-x) (1 - exp(-x)), with x = t/tau. The shaded area, the energy that goes into the coil, is
E I_f tau / 2 = L I_f^2 / 2 (the integral of the difference from 0 to infinity is 1/2)."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

XS = np.linspace(0, 6, 241)
PB = 1 - np.exp(-XS)
PR = PB ** 2
AREA = float(np.sum((PB - PR)[1:] + (PB - PR)[:-1]) / 2 * (XS[1] - XS[0]))
assert abs(AREA - 0.5) < 0.01         # the tail after x = 6 is exp(-6) - exp(-12)/2, about 0.0025
assert abs(max(PB - PR) - 0.25) < 1e-3 and abs(XS[np.argmax(PB - PR)] - math.log(2)) < 0.03

ALT = ("A graph of power against t over tau. The power of the battery rises from 0 toward 1. The heating of the "
       "resistor starts at zero with zero slope and rises toward the same value more slowly. The shaded area between "
       "the two curves is the energy that goes into the coil; it is largest near 0.7 tau and dies away after a few tau.")


@figure("e1-11-lr-energy", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lr_energy(c):
    f = ph.Frame(c, (0, 6), (0, 1.1), box=(0, 0, 3.6, 2.0))
    f.axes("t/\\tau", "P/(\\mathcal{E}I_\\mathrm{f})", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 0.25, 0.5, 0.75, 1])
    c.region(list(f.pts(XS, PB)) + list(f.pts(XS[::-1], PR[::-1])), color="accent", k=0.75)
    f.curve((XS, PB), color="accent", label=r"\mathcal{E}I", at=0.45, pos="above left")
    f.curve((XS, PR), color="ink", width=style.VECTOR, dash="dashed", label="I^2R", at=0.3, pos="below right")
    c.text(f(2.0, 0.3), "into the coil", pos="right", size="small")
    c.arrow(f(2.0, 0.33), f(1.25, 0.58), color="ink")
