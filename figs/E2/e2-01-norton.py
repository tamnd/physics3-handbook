"""E2, Chapter 1, fig:ckt-norton. The Thevenin and the Norton equivalents of one network give the same line.

(a) The Thevenin equivalent: V_Th in series with R_Th. (b) The Norton equivalent: a current source I_N = V_Th/R_Th in
parallel with R_N = R_Th. (c) The terminal voltage against the current that leaves a: V = V_Th - R_Th I. The Thevenin
source is where the line meets the voltage axis (no current, the open circuit), and the Norton source is where it
meets the current axis (no voltage, the short circuit).
"""

from _e2_01 import current_source, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Three panels. The first is the Thevenin equivalent: an ideal voltage source V Th in series with a resistor "
       "R Th, joined to the terminals a and b. The second is the Norton equivalent: an ideal current source I N in "
       "parallel with a resistor R N, joined to the same terminals. The third is a graph of the terminal voltage V "
       "against the current I: one straight line that falls from V Th on the voltage axis to I N on the current "
       "axis.")


@figure("e2-01-norton", size=(FULL, 1.8), panels=3, alt=ALT)
def norton(a, b, c):
    # (a) the Thevenin form
    ph.battery(a, (0, 0.3), (0, 0.9), r"V_\mathrm{Th}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 0.9), (0, 1.3)])
    ph.resistor(a, (0, 1.3), (1.2, 1.3), r"R_\mathrm{Th}", size=0.6, side=1)
    ph.wire(a, [(0, 0.3), (1.2, 0.3)])
    terminal(a, (1.2, 1.3), "a")
    terminal(a, (1.2, 0.3), "b")
    a.caption = "Thévenin"
    # (b) the Norton form
    current_source(b, (0, 0.3), (0, 1.3), r"I_\mathrm{N}", side=1)
    ph.wire(b, [(0, 1.3), (1.4, 1.3)])
    ph.wire(b, [(0, 0.3), (1.4, 0.3)])
    ph.resistor(b, (0.75, 1.3), (0.75, 0.3), r"R_\mathrm{N}", size=0.55, side=-1)
    ph.junction(b, (0.75, 1.3))
    ph.junction(b, (0.75, 0.3))
    terminal(b, (1.4, 1.3), "a")
    terminal(b, (1.4, 0.3), "b")
    b.caption = "Norton"
    # (c) the line of both
    f = ph.Frame(c, (0, 1.2), (0, 1.2), box=(0, 0, 1.6, 1.6))
    f.axes("I", "V", xticks=[], yticks=[], grid=False, over=0.12)
    f.curve(lambda i: 1.0 - i, 0, 1.0)
    f.point(0, 1.0)
    f.point(1.0, 0)
    c.label(f(0, 1.0), r"V_\mathrm{Th}", pos="left", size="footnotesize")
    c.label(f(1.0, 0), r"I_\mathrm{N}", pos="below", size="footnotesize")
    c.label(f(0.5, 0.5), r"-R_\mathrm{Th}", pos="above right", size="footnotesize")
    c.caption = "the same line"
