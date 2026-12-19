"""E1, Chapter 5, fig:cap-series-parallel. Left: C1 and C2 in parallel across a battery V. Right: C1 and C2 in
series across a battery V, with the charges +Q, -Q, +Q, -Q on the four plates; the dashed box holds the right plate
of C1, the left plate of C2 and the wire between them, a conductor joined to nothing else. Below each circuit is the
rule for its equivalent capacitance."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two circuits. Left: a battery V with two capacitors C1 and C2 side by side, each joined across the battery. "
       "Below it: C eq equals C1 plus C2. Right: a battery V with C1 and C2 one after the other in a single loop. "
       "The plates carry plus Q, minus Q, plus Q and minus Q from left to right. A dashed box surrounds the inner "
       "plates of the two capacitors and the wire between them. Below it: one over C eq equals one over C1 plus "
       "one over C2.")


@figure("e1-05-series-parallel", size=(FULL, 1.9), alt=ALT)
def series_parallel(c):
    c.view(-0.6, 7.4, -0.75, 2.45)
    top, bot = 1.6, 0.0
    # parallel
    ph.battery(c, (0.0, bot), (0.0, top), label="V", side=1)
    ph.wire(c, [(0.0, top), (2.4, top), (2.4, 1.15)])
    ph.wire(c, [(0.0, bot), (2.4, bot), (2.4, 0.45)])
    ph.capacitor(c, (1.2, top), (1.2, bot), label="C_1", side=-1, size=0.18)
    ph.capacitor(c, (2.4, 1.15), (2.4, 0.45), label="C_2", side=-1, size=0.18)
    ph.junction(c, (1.2, top))
    ph.junction(c, (1.2, bot))
    c.label((1.2, -0.45), r"C_\mathrm{eq} = C_1 + C_2", pos="center")
    # series
    x0 = 4.0
    ph.battery(c, (x0, bot), (x0, top), label="V", side=1)
    ph.capacitor(c, (x0, top), (5.2, top), size=0.18)
    ph.capacitor(c, (5.2, top), (6.4, top), size=0.18)
    ph.wire(c, [(6.4, top), (6.8, top), (6.8, bot), (x0, bot)])
    c.label((4.6, 1.15), "C_1", pos="below", gap=1)
    c.label((5.8, 1.15), "C_2", pos="below", gap=1)
    for x, s, pos, col in ((4.51, "+Q", "above left", "accent"), (4.69, "-Q", "above right", "ink"),
                           (5.71, "+Q", "above left", "accent"), (5.89, "-Q", "above right", "ink")):
        c.label((x, 1.92), s, pos=pos, color=col, gap=1)
    c.rounded_rect(4.6, 1.33, 5.8, 1.87, 0.06, color="muted", width=0.7, dash="dashed")
    c.label((5.4, -0.45), r"1/C_\mathrm{eq} = 1/C_1 + 1/C_2", pos="center")
