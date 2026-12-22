"""E1, Chapter 6, fig:cur-kirchhoff. The two rules of Kirchhoff.

(a) The junction rule: the currents I1 and I2 flow into a junction and I3 flows out, so I1 + I2 = I3. (b) The signs
of the loop rule. A walk across a source from - to + gains the emf, and from + to - loses it. A walk across a
resistor in the direction of the current loses IR, and against the current gains IR.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. The first shows three wires that meet at a junction dot. The currents I1 and I2 flow in along two "
       "wires and the current I3 flows out along the third, and the panel says I1 plus I2 equals I3. The second "
       "panel is a table of four small drawings. A cell crossed from its minus plate to its plus plate gives a "
       "change of potential plus script E; crossed the other way it gives minus script E. A resistor with a "
       "current I crossed in the direction of the current gives minus I R; crossed against the current it gives "
       "plus I R. A dashed arrow beside each part shows the direction of the walk.")


def walk(c, x0, x1, y):
    """The dashed arrow of the walk below a part from x0 to x1."""
    c.path([(x0, y - 0.38), (x1, y - 0.38)], color="muted", width=style.CTRL, dash="dashed", arrow="->")


@figure("e1-06-kirchhoff", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 2.1), alt=ALT)
def kirchhoff(a, b):
    # (a) the junction rule
    o = (0.0, 0.0)
    ph.wire(a, [(-1.1, 0.7), o])
    ph.wire(a, [(-1.1, -0.7), o])
    ph.wire(a, [o, (1.1, 0.0)])
    ph.junction(a, o)
    ph.current(a, (-1.1, 0.7), o, "I_1", t=0.5, side=1)
    ph.current(a, (-1.1, -0.7), o, "I_2", t=0.5, side=-1)
    ph.current(a, o, (1.1, 0.0), "I_3", t=0.55, side=1)
    a.label((0.0, -1.0), r"I_1 + I_2 = I_3", pos="center")
    a.caption = "junction rule"
    # (b) the signs of the loop rule: the cell on the left, the resistor on the right, the walk to the right in
    # the top row and to the left in the bottom row
    for y, right in ((1.0, True), (-0.2, False)):
        ph.battery(b, (0.0, y), (1.0, y), None, size=0.14, plate=0.24)
        ph.wire(b, [(-0.15, y), (0.0, y)])
        ph.wire(b, [(1.0, y), (1.15, y)])
        walk(b, -0.1, 1.1, y) if right else walk(b, 1.1, -0.1, y)
        b.label((1.3, y), r"\Delta V = +\mathcal{E}" if right else r"\Delta V = -\mathcal{E}", pos="right")
        ph.resistor(b, (2.9, y), (3.9, y), None, size=0.7)
        ph.current(b, (2.9, y), (3.9, y), "I", t=0.5, side=1, off=0.26)
        walk(b, 2.9, 3.9, y) if right else walk(b, 3.9, 2.9, y)
        b.label((4.05, y), r"\Delta V = -IR" if right else r"\Delta V = +IR", pos="right")
    b.text((0.5, -0.95), "walk", pos="center", size="footnotesize", color="muted")
    b.text((3.4, -0.95), "walk", pos="center", size="footnotesize", color="muted")
    b.caption = "signs of the loop rule"
