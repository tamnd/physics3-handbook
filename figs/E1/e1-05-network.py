"""E1, Chapter 5, fig:cap-network. The network of ex:cap-network in three stages. First: a 12 V battery, C1 = 2.0 uF
and C2 = 4.0 uF in parallel, in series with C3 = 3.0 uF. Second: the pair replaced by C12 = 6.0 uF. Third: C12 and
C3 replaced by Ceq = 2.0 uF."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Three circuits in a row, joined by arrows. First: a 12 volt battery; on the top wire two capacitors, C1 of "
       "2.0 microfarads and C2 of 4.0 microfarads, side by side in parallel; then C3 of 3.0 microfarads down the "
       "right side. Second: the pair is replaced by one capacitor C12 of 6.0 microfarads, in series with C3. Third: "
       "a single capacitor C eq of 2.0 microfarads across the battery.")




@figure("e1-05-network", size=(FULL, 1.25), alt=ALT)
def network(c):
    c.view(-1.1, 12.9, -0.5, 2.6)
    top, bot = 1.5, 0.0
    # stage 1
    ph.battery(c, (0.0, bot), (0.0, top), label=r"12\,\mathrm{V}", side=1)
    ph.wire(c, [(0.0, top), (0.4, top)])
    ph.wire(c, [(0.4, 2.0), (0.4, 1.0)])
    ph.wire(c, [(1.6, 2.0), (1.6, 1.0)])
    ph.capacitor(c, (0.4, 2.0), (1.6, 2.0), size=0.16)
    ph.capacitor(c, (0.4, 1.0), (1.6, 1.0), size=0.16)
    c.label((1.0, 2.2), r"C_1 = 2.0\,\mu\mathrm{F}", pos="above", gap=1)
    c.label((1.2, 0.78), r"C_2 = 4.0\,\mu\mathrm{F}", pos="below", gap=1)
    ph.wire(c, [(1.6, top), (2.3, top)])
    ph.capacitor(c, (2.3, top), (2.3, bot), size=0.16)
    c.label((2.55, 0.75), r"C_3 = 3.0\,\mu\mathrm{F}", pos="right")
    ph.wire(c, [(2.3, bot), (0.0, bot)])
    c.arrow((4.45, 0.75), (4.9, 0.75), color="muted", width=1.0)
    # stage 2
    x0 = 5.35
    ph.battery(c, (x0, bot), (x0, top), side=1)
    ph.capacitor(c, (x0, top), (x0 + 1.4, top), size=0.16)
    c.label((x0 + 0.7, top + 0.25), r"C_{12} = 6.0\,\mu\mathrm{F}", pos="above", gap=1)
    ph.capacitor(c, (x0 + 1.4, top), (x0 + 1.4, bot), size=0.16)
    c.label((x0 + 1.65, 0.75), r"C_3 = 3.0\,\mu\mathrm{F}", pos="right")
    ph.wire(c, [(x0 + 1.4, bot), (x0, bot)])
    c.arrow((8.95, 0.75), (9.4, 0.75), color="muted", width=1.0)
    # stage 3
    x0 = 9.85
    ph.battery(c, (x0, bot), (x0, top), side=1)
    ph.wire(c, [(x0, top), (x0 + 0.8, top)])
    ph.capacitor(c, (x0 + 0.8, top), (x0 + 0.8, bot), size=0.16)
    ph.wire(c, [(x0 + 0.8, bot), (x0, bot)])
    c.label((x0 + 1.0, 0.75), r"C_\mathrm{eq} = 2.0\,\mu\mathrm{F}", pos="right")
