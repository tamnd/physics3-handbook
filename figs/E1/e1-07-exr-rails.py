"""E1, Chapter 7, fig:mag-exr-rails. A rod on two rails, seen from above, for exr:mag-rails.

The rails run along x, 20 cm apart; the battery on the left joins them; the rod lies across them. The current goes
along the upper rail to the right, down through the rod (-y), and back along the lower rail. B points down, which
is into the page from above. The figure gives no answer.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_07 import crosses

ALT = ("Two long parallel rails run across the page, seen from above, joined on the left by a battery. A metal rod "
       "lies across the rails. Arrows show the current along the upper rail to the right, down through the rod, "
       "and back along the lower rail. Crosses show a field into the page. The distance between the rails is "
       "20 cm.")


@figure("e1-07-exr-rails", size=(WIDE * 0.75, 1.7), alt=ALT)
def rails(c):
    crosses(c, 0.5, 4.0, -0.75, 0.75, step=0.5, size=0.05, skip=lambda x, y: abs(abs(y) - 0.6) < 0.2 or
            abs(x - 2.5) < 0.2)
    ph.wire(c, [(4.5, 0.6), (0, 0.6), (0, 0.35)])
    ph.battery(c, (0, -0.35), (0, 0.35), None, size=0.12, plate=0.22)
    ph.wire(c, [(0, -0.35), (0, -0.6), (4.5, -0.6)])
    c.polygon([(2.42, -0.75), (2.58, -0.75), (2.58, 0.75), (2.42, 0.75)], fill="white", color="ink",
              width=style.VECTOR)
    ph.current(c, (1.0, 0.6), (2.0, 0.6), side=1)
    ph.current(c, (2.5, 0.4), (2.5, -0.4), side=-1, label="I")
    c.label((4.0, 0.75), r"\mathbf{B}", pos="right", color="accent")
    ph.dimension(c, (4.5, -0.6), (4.5, 0.6), r"20\ \mathrm{cm}", offset=-0.25)
    c.text((2.5, 0.8), "rod", pos="above", size="small")
