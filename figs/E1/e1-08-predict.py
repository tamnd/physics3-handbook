"""E1, Chapter 8, fig:bsv-predict. The two questions of the Predict section. (a) Two long parallel wires with
currents in the same direction: attract, repel or neither? (b) Two long coils with the same turns on each metre and
the same current, one of radius R and one of radius 3R: which has the stronger field at its centre? Drawings only;
the coils are drawn as side views with the same spacing of the turns."""

import numpy as np
from _e1_08 import current_arrow

from phb.figlib import WIDE, figure, style

ALT = ("(a) Two long vertical wires side by side, each with an arrow up for the current I, and a question mark "
       "between them. (b) Two coils seen from the side, drawn as rows of turns with the same spacing: a thin coil of "
       "radius R and a coil three times as wide, of radius 3R, each with the current I, and a question mark between "
       "them.")


def coil_side(c, x0, x1, r, n):
    """A coil seen from the side: n turns from x0 to x1, each a slanted line in front and a dashed line behind."""
    xs = np.linspace(x0, x1, n)
    dx = (x1 - x0) / (n - 1)
    for x in xs:
        c.segment((x, -r), (x + 0.5 * dx, r), color="ink", width=style.VECTOR)
        c.segment((x + 0.5 * dx, r), (x + dx, -r), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((x0 - 0.15, 0), (x1 + dx + 0.15, 0), color="muted", width=style.CONSTR, dash="dashed")


@figure("e1-08-predict", size=(WIDE, 2.0), panels=2, ratios=(0.7, 1.3), share=False, alt=ALT)
def predict(a, b):
    current_arrow(a, (-0.6, -1.5), (-0.6, 1.5), label="I", pos="left")
    current_arrow(a, (0.6, -1.5), (0.6, 1.5), label="I", pos="right")
    a.text((0, 0), "?", size="Large")
    a.caption = "two wires"

    coil_side(b, -2.6, -1.4, 0.3, 7)
    b.label((-2.0, 0.3), "R", pos="above", gap=4)
    coil_side(b, 0.0, 2.4, 0.9, 13)
    b.label((1.3, 0.9), "3R", pos="above", gap=4)
    b.text((-0.65, 0), "?", size="Large")
    b.caption = "two coils"
