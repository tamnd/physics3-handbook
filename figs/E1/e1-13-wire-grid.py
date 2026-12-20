"""E1, Chapter 13, fig:emw-wire-grid. A grid of vertical wires as a polarizer, seen face on.

(a) The incident E is along the wires: it drives currents I up and down the wires, and the wave does not pass.
(b) The incident E is across the wires: no current can flow far across a thin wire, and the wave passes. The axis
of the polarizer (dashed) is across the wires.
"""

import numpy as np

from phb.figlib import FULL, figure, style

XS = np.linspace(-1.0, 1.0, 9)

ALT = ("Two panels, each a square frame with nine vertical wires. In the first, a large arrow E points up along the "
       "wires, and small arrows I on some wires show currents along them; the words below say that the wave is "
       "stopped. In the second, a large arrow E points to the right, across the wires, and a dashed line across the "
       "wires marks the axis; the words below say that the wave passes.")


def grid(c):
    c.view(-1.5, 1.5, -1.55, 1.35)
    c.polygon([(-1.2, -1.2), (1.2, -1.2), (1.2, 1.2), (-1.2, 1.2)], color="ink", width=style.VECTOR)
    for x in XS:
        c.segment((x, -1.2), (x, 1.2), color="muted", width=style.VECTOR)


@figure("e1-13-wire-grid", size=(FULL * 0.75, 2.0), panels=2, alt=ALT)
def wire_grid(a, b):
    grid(a)
    a.arrow((0, -0.7), (0, 0.7), color="ink", width=style.CURVE, label="\\mathbf{E}", pos="right")
    for x in (XS[1], XS[2], XS[6], XS[7]):
        a.arrow((x, 0.25), (x, 0.75), color="series2", width=style.VECTOR)
    a.label((XS[7], 0.75), "I", pos="right", color="series2")
    a.text((0, -1.2), "stopped", pos="below", size="small")
    grid(b)
    b.segment((-1.35, 0), (1.35, 0), color="ink", width=style.CTRL, dash="dashed")
    b.text((1.2, 0.05), "axis", pos="above left", size="small")
    b.arrow((-0.7, -0.45), (0.7, -0.45), color="ink", width=style.CURVE, label="\\mathbf{E}", pos="below")
    b.text((0, -1.2), "passes", pos="below", size="small")
