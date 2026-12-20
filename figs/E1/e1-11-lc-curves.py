"""E1, Chapter 11, fig:lac-lc-curves. (a) The charge q = q0 cos(w0 t) and the current I = -q0 w0 sin(w0 t) of an LC
circuit, each over its largest value, against t/T: the current is a quarter of a period ahead of the charge.
(b) The energies of the capacitor, q^2/(2C), and of the coil, L I^2/2, over the total: cos^2 and sin^2, which add to 1
and each average 1/2 over a period."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, 2, 801)
assert abs(np.mean(np.cos(2 * math.pi * TS[:-1]) ** 2) - 0.5) < 1e-9

ALT = ("Two graphs against t over T from 0 to 2. The first shows the charge as a cosine and the current as a minus "
       "sine, each between minus 1 and 1. The second shows the energy of the capacitor as cosine squared and the "
       "energy of the coil as sine squared, both between 0 and 1, with their sum, a flat line at 1.")


@figure("e1-11-lc-curves", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lc_curves(a, b):
    f = ph.Frame(a, (0, 2), (-1.1, 1.1), box=(0, 0, 3.0, 2.2))
    f.axes("t/T", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-1, 0, 1], xat=0)
    f.curve(lambda t: math.cos(2 * math.pi * t), color="accent", label="q/q_0", at=0.5, pos="above")
    f.curve(lambda t: -math.sin(2 * math.pi * t), color="ink", width=style.VECTOR, dash="dashed",
            label="I/I_\\mathrm{max}", at=0.875, pos="above")
    a.caption = "charge and current"

    g = ph.Frame(b, (0, 2), (0, 1.45), box=(0, 0, 3.0, 2.2))
    g.axes("t/T", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1])
    g.curve(lambda t: 1.0, color="muted", width=style.CTRL, label="U_E + U_B", at=0.8, pos="above")
    g.curve(lambda t: math.cos(2 * math.pi * t) ** 2, color="accent")
    g.curve(lambda t: math.sin(2 * math.pi * t) ** 2, color="ink", width=style.VECTOR, dash="dashed")
    for t0, name in ((0.5, "U_E"), (0.75, "U_B")):        # a leader from each name to a peak of its curve
        b.arrow(g(t0 + 0.12, 1.3), g(t0 + 0.04, 0.95), color="ink")
        b.label(g(t0 + 0.12, 1.3), name, pos="above right")
    b.caption = "the two energies over the total"
