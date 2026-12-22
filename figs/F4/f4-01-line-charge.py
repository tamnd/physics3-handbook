"""F4, Chapter 1, fig:anf-line-charge. The complex potential of a line charge, -(lambda/(2 pi eps0)) ln z.

A positive line charge at the origin, at right angles to the page. The equipotentials Re ln z = ln s = const are the
circles s = 0.2, 0.4, 0.8 and 1.6 (dashed), one step ln 2 of ln s apart, so one step (lambda/(2 pi eps0)) ln 2 of the
potential apart. The field lines Im ln z = theta = const are the eight rays (arrows outward), equal steps of the
stream function psi = -(lambda/(2 pi eps0)) theta. On the cut along the negative axis (accent) theta jumps from pi to
-pi, and psi from -lambda/(2 eps0) above the cut to +lambda/(2 eps0) below it: a jump of lambda/eps0.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

RADII = [0.2, 0.4, 0.8, 1.6]
assert np.allclose(np.diff(np.log(RADII)), math.log(2))

ALT = ("A positive line charge at the centre, seen end on. Four dashed circles round it, with radii in the ratios "
       "1, 2, 4 and 8, are the equipotentials. Eight straight field lines leave the charge with "
       "arrows pointing out. A thick "
       "coloured line runs from the charge to the left along the negative axis: the cut. Above it the stream "
       "function is labelled minus lambda over 2 epsilon nought, and below it plus lambda over 2 epsilon nought.")


@figure("f4-01-line-charge", size=(HALF, 1.9), alt=ALT)
def line_charge(c):
    c.view(-3.7, 2.0, -2.0, 2.0)
    for r in RADII:
        c.circle((0.0, 0.0), r, color="muted", width=style.CTRL, dash="dashed")
    for k in range(8):
        th = (k + 0.5) * math.pi / 4
        u = np.array([math.cos(th), math.sin(th)])
        c.path([0.2 * u, 1.9 * u], color="ink", width=style.VECTOR)
        c.arrow(1.1 * u, 1.25 * u, color="ink", width=style.VECTOR)
    c.segment((-3.6, 0.0), (-0.2, 0.0), color="accent", width=2.0)
    ph.charge(c, (0.0, 0.0), 1, r=0.16)
    c.label((-2.8, 0.05), "\\psi \\to -\\lambda/2\\varepsilon_0", pos="above", color="accent")
    c.label((-2.8, -0.05), "\\psi \\to \\lambda/2\\varepsilon_0", pos="below", color="accent")
