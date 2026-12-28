"""E2, Chapter 3, fig:dio-exr-backup. The clock of Exercise exr:dio-backup, fed from two sources through two diodes.

A USB supply of 5.0 V and a coin cell of 3.0 V, each through a diode (anode at the source) to the node of the clock,
which takes 1.0 mA. All three share the bottom wire.
"""

from _e2_01 import black_box, diode

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A circuit. Two sources stand side by side on a common bottom wire: on the left a USB supply of 5.0 volts, "
       "on the right a coin cell of 3.0 volts. The top of each goes through its own diode, pointing right, to one "
       "node, and from the node a box marked clock goes down to the bottom wire. An arrow marks the current of 1.0 "
       "milliampere into the clock.")


@figure("e2-03-exr-backup", size=(3.2, 1.9), alt=ALT)
def backup(c):
    ph.battery(c, (0, 0.5), (0, 1.0), r"5.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    c.text((-0.29, 0.55), "USB", pos="left", size="footnotesize")
    ph.wire(c, [(0, 1.0), (0, 1.6), (0.9, 1.6)])
    diode(c, (0.9, 1.6), (1.6, 1.6))
    ph.battery(c, (0.9, 0.3), (0.9, 0.7), r"3.0\ \mathrm{V}", size=0.12, plate=0.22, side=-1)
    c.text((1.19, 0.32), "coin cell", pos="right", size="footnotesize")
    ph.wire(c, [(0.9, 0.7), (0.9, 1.0), (1.0, 1.0)])
    diode(c, (1.0, 1.0), (1.6, 1.0))
    ph.wire(c, [(1.6, 1.6), (2.25, 1.6), (2.25, 1.0), (1.6, 1.0)])
    ph.junction(c, (2.25, 1.0))
    ph.wire(c, [(2.25, 1.0), (2.25, 0.85)])
    black_box(c, 1.95, 0.4, 2.55, 0.85, "clock")
    ph.current(c, (2.25, 0.4), (2.25, 0.0), label=r"1.0\ \mathrm{mA}", side=1, t=0.5, length=0.25)
    ph.wire(c, [(2.25, 0.4), (2.25, 0.0), (0, 0), (0, 0.5)])
    ph.wire(c, [(0.9, 0.0), (0.9, 0.3)])
    ph.junction(c, (0.9, 0.0))
