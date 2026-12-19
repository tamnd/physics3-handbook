"""E1, Chapter 5, fig:cap-exr-network (exr:cap-network2). C1 = 1.0 uF and C2 = 3.0 uF in series form one branch;
C3 = 2.0 uF is a second branch in parallel with it; the two branches are in series with C4 = 4.0 uF across a 10 V
battery."""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A circuit. A 10 volt battery on the left. The top wire splits into two branches: the upper branch has C1 "
       "of 1.0 microfarad and C2 of 3.0 microfarads one after the other, and the lower branch has C3 of 2.0 "
       "microfarads. The branches join again, and the wire goes through C4 of 4.0 microfarads on the right side and "
       "back to the battery.")


@figure("e1-05-exr-network", size=(WIDE, 1.7), alt=ALT)
def exr_network(c):
    c.view(-1.0, 5.6, -0.4, 2.6)
    top, bot = 1.5, 0.0
    ph.battery(c, (0.0, bot), (0.0, top), label=r"10\,\mathrm{V}", side=1)
    ph.wire(c, [(0.0, top), (0.6, top)])
    ph.wire(c, [(0.6, 2.1), (0.6, 0.9)])
    ph.wire(c, [(3.0, 2.1), (3.0, 0.9)])
    ph.junction(c, (0.6, top))
    ph.junction(c, (3.0, top))
    ph.capacitor(c, (0.6, 2.1), (1.8, 2.1), size=0.16)
    ph.capacitor(c, (1.8, 2.1), (3.0, 2.1), size=0.16)
    ph.capacitor(c, (0.6, 0.9), (3.0, 0.9), size=0.16)
    c.label((1.2, 2.3), r"C_1 = 1.0\,\mu\mathrm{F}", pos="above", gap=1)
    c.label((2.4, 1.9), r"C_2 = 3.0\,\mu\mathrm{F}", pos="below", gap=1)
    c.label((1.8, 0.7), r"C_3 = 2.0\,\mu\mathrm{F}", pos="below", gap=1)
    ph.wire(c, [(3.0, top), (3.8, top)])
    ph.capacitor(c, (3.8, top), (3.8, bot), size=0.16)
    c.label((4.05, 0.75), r"C_4 = 4.0\,\mu\mathrm{F}", pos="right")
    ph.wire(c, [(3.8, bot), (0.0, bot)])
