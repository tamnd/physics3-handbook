"""E2, Chapter 3, fig:dio-bridge. The bridge rectifier, and the path of the current in each half-cycle.

The four diodes stand in two rows, all pointing right: the left ends (the anodes of the left pair) join the - rail on
the left, the right ends (the cathodes of the right pair) the + rail on the right, and the source v sits between the
middles of the rows. The load R_L hangs from the + rail and returns under the bridge to the - rail. (a) The top of the
source positive: the top right and the bottom left diodes conduct. (b) The bottom positive: the bottom right and the
top left diodes conduct. In both the current goes down through the load.
"""

from _e2_01 import diode
from _e2_02 import ac_source

from phb.figlib import FILL, FULL, figure, tint
from phb.figlib import physics as ph

TL, TR, BL, BR = ((0, 1.6), (1, 1.6)), ((1, 1.6), (2, 1.6)), ((0, 0), (1, 0)), ((1, 0), (2, 0))

ALT = ("Two copies of the same circuit. Four diodes stand in two rows, top and bottom, all pointing right. A source "
       "of a sine sits upright between the middles of the two rows. The right ends of the rows join a rail on the "
       "right, which feeds a load resistor that returns under the bridge to a rail on the left, joined to the left "
       "ends of the rows. In the first copy the top of the source is positive: the top right and bottom left diodes "
       "are drawn thick, and the path of the current runs from the top of the source through the top right diode, "
       "down through the load, and back through the bottom left diode. In the second copy the bottom of the source "
       "is positive: the bottom right and top left diodes are thick, and the current still runs down through the "
       "load.")


def bridge(c, on, path, plus):
    c.path(path, color=tint("accent", 0.7), width=4.5, layer=FILL)
    for d in (TL, TR, BL, BR):
        lit = d in on
        diode(c, *d, size=0.3, color="accent" if lit else "ink")
        if lit:
            c.path(list(d), color="accent", width=1.4)
    ph.wire(c, [(0, 0), (0, 1.6)])
    ph.wire(c, [(2, 0), (2, 1.6)])
    ac_source(c, (1, 0), (1, 1.6), "v", side=1)
    ph.wire(c, [(2, 1.6), (2.8, 1.6)])
    ph.resistor(c, (2.8, 1.6), (2.8, 0.0), r"R_\mathrm{L}", size=0.6, side=-1)
    ph.wire(c, [(2.8, 0.0), (2.8, -0.4), (0, -0.4), (0, 0)])
    for p in ((0, 0), (2, 1.6), (1, 1.6), (1, 0)):
        ph.junction(c, p)
    c.label(plus, "+", pos="center", size="footnotesize", gap=0, color="accent")
    ph.current(c, (2, 1.6), (2.8, 1.6), label="I", side=1)


@figure("e2-03-bridge", size=(FULL, 2.1), panels=2, alt=ALT)
def bridge_fig(a, b):
    bridge(a, (TR, BL), [(1, 1.6), (2, 1.6), (2.8, 1.6), (2.8, -0.4), (0, -0.4), (0, 0), (1, 0), (1, 1.6)],
           (1.18, 1.32))
    a.caption = "the top of the source positive"
    bridge(b, (BR, TL), [(1, 0), (2, 0), (2, 1.6), (2.8, 1.6), (2.8, -0.4), (0, -0.4), (0, 1.6), (1, 1.6),
                         (1, 0)], (1.18, 0.28))
    b.caption = "the bottom of the source positive"
