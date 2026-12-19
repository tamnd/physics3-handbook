"""E1, Chapter 4, fig:pot-electron-gun. An electron accelerated through 100 V.

(a) The set-up: a hot cathode at V = 0 and a plane anode with a hole at V = 100 V, joined by a 100 V battery. The
electrons start at rest and speed up across the gap. Their dots are drawn at the places of equal time steps of a
uniform field, so the gaps between them grow as t^2. (b) The energies across the gap of a uniform field: the
potential energy -eV of an electron falls from 0 to -100 eV, the kinetic energy grows from 0 to 100 eV, and the sum
stays zero.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D = 2.0                     # the gap in the drawing
XS = [D * (k / 6) ** 2 for k in range(1, 6)]     # the places after equal times, x = a t^2 / 2
assert all(b - a > 0 for a, b in zip(XS[:-1], XS[1:], strict=True))
assert np.allclose(np.diff(np.diff(XS)), np.diff(np.diff(XS))[0])     # equal second differences: uniform a

ALT = ("Two panels. The first shows a hot cathode on the left at 0 volts and a plate anode with a hole on the right "
       "at 100 volts, joined below by a battery. Electrons drawn as dots leave the cathode and move to the right, "
       "farther apart as they speed up. The second panel is a graph across the gap: the kinetic energy rises along "
       "a straight line from 0 to 100 electronvolts, the potential energy falls from 0 to minus 100, and the sum is "
       "zero all the way.")


@figure("e1-04-electron-gun", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def gun(a, b):
    # the cathode and the anode
    a.path([(0, -0.9), (0, 0.9)], color="ink", width=2.0)
    a.path([(D, -0.9), (D, -0.12)], color="ink", width=2.0)
    a.path([(D, 0.12), (D, 0.9)], color="ink", width=2.0)
    a.text((0, 0.9), "cathode", pos="above", size="small")
    a.text((D, 0.9), "anode", pos="above", size="small")
    a.label((0, -0.9), r"V = 0", pos="left", gap=4)
    a.label((D, -0.9), r"V = 100\ \mathrm{V}", pos="right", gap=4)
    for x in XS:
        a.point((x, 0), color="ink", r=2.0)
    a.arrow((XS[-1] + 0.15, 0), (D + 0.7, 0), color="ink", width=style.VECTOR, label="e^-", pos="above")
    ph.wire(a, [(0, -0.9), (0, -1.5), (0.6, -1.5)])
    ph.battery(a, (0.6, -1.5), (1.4, -1.5), r"100\ \mathrm{V}", size=0.12, plate=0.22, side=-1)
    ph.wire(a, [(1.4, -1.5), (D, -1.5), (D, -0.9)])
    a.caption = "the gun"

    f = ph.Frame(b, (0, 1), (-100, 100), box=(0, 0, 2.6, 3.0))
    f.axes("x/d", r"K,\ U", yunit="eV", xticks=[0, 0.5, 1], yticks=[-100, -50, 0, 50, 100], xat=-100)
    f.curve(lambda x: 100 * x, color="accent", label="K", at=0.8, pos="above left")
    f.curve(lambda x: -100 * x, color="ink", dash="dashed", label="U = -eV", at=0.75, pos="below left")
    f.curve(lambda x: 0.0, color="ink", width=style.VECTOR, dash="dotted", label="K + U", at=0.9, pos="above")
    b.caption = "the energies"
