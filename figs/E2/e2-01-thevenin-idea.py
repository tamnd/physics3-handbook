"""E2, Chapter 1, fig:ckt-thevenin-idea. A linear network and its Thevenin equivalent give the same line.

(a) A box of sources and resistors, seen only from its terminals a and b. (b) The equivalent: an ideal voltage source
V_Th in series with R_Th. (c) The terminal voltage against the current that leaves a: V = V_Th - R_Th I, which meets
the voltage axis at the open-circuit voltage V_oc = V_Th and the current axis at the short-circuit current
I_sc = V_Th/R_Th. Both (a) and (b) give this one line, so no load joined to a and b can tell them apart.
"""

from _e2_01 import black_box, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Three panels. The first is a grey box labelled linear network, with two terminals a and b on its right. "
       "The second is the equivalent: an ideal voltage source V Th in series with a resistor R Th, joined to the "
       "terminals a and b. The third is a graph of the terminal voltage V against the current I: a straight line "
       "that falls from V oc on the voltage axis to I sc on the current axis, with the slope minus R Th.")


@figure("e2-01-thevenin-idea", size=(FULL, 1.8), panels=3, alt=ALT)
def thevenin_idea(a, b, c):
    # (a) the network
    black_box(a, 0, 0, 1.4, 1.6, "linear network")
    ph.wire(a, [(1.4, 1.3), (1.8, 1.3)])
    ph.wire(a, [(1.4, 0.3), (1.8, 0.3)])
    terminal(a, (1.8, 1.3), "a")
    terminal(a, (1.8, 0.3), "b")
    a.caption = "the network"
    # (b) the equivalent
    ph.battery(b, (0, 0.3), (0, 0.9), r"V_\mathrm{Th}", size=0.12, plate=0.22, side=1)
    ph.wire(b, [(0, 0.9), (0, 1.3)])
    ph.resistor(b, (0, 1.3), (1.2, 1.3), r"R_\mathrm{Th}", size=0.6, side=1)
    ph.wire(b, [(0, 0.3), (1.2, 0.3)])
    terminal(b, (1.2, 1.3), "a")
    terminal(b, (1.2, 0.3), "b")
    b.caption = "the equivalent"
    # (c) the line of both
    f = ph.Frame(c, (0, 1.2), (0, 1.2), box=(0, 0, 1.6, 1.6))
    f.axes("I", "V", xticks=[], yticks=[], grid=False, over=0.12)
    f.curve(lambda i: 1.0 - i, 0, 1.0)
    f.point(0, 1.0)
    f.point(1.0, 0)
    c.label(f(0, 1.0), r"V_\mathrm{oc}", pos="left", size="footnotesize")
    c.label(f(1.0, 0), r"I_\mathrm{sc}", pos="below", size="footnotesize")
    c.label(f(0.5, 0.5), r"-R_\mathrm{Th}", pos="above right", size="footnotesize")
    c.caption = "the same line"
