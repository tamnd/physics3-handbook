"""E2, Chapter 1, fig:ckt-thevenin-divider. The divider of E1 and its Thevenin equivalent.

(a) 10 kohm above 10 kohm across 9.0 V, with a load R_L across the lower resistor. (b) The equivalent: the open-circuit
voltage 9.0 x 10/20 = 4.5 V in series with the two resistors in parallel, 5.0 kohm, and the same load. With
R_L = 10 kohm both give 4.5 x 10/15 = 3.0 V.
"""

from _e2_01 import ground, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

VS, R1, R2, RL = 9.0, 10.0, 10.0, 10.0
V_TH, R_TH = VS * R2 / (R1 + R2), R1 * R2 / (R1 + R2)
PAR = R2 * RL / (R2 + RL)
assert abs(V_TH - 4.5) < 1e-12 and abs(R_TH - 5.0) < 1e-12
assert abs(VS * PAR / (R1 + PAR) - 3.0) < 1e-12 and abs(V_TH * RL / (R_TH + RL) - 3.0) < 1e-12

ALT = ("Two circuits. In the first, a source of 9.0 volts feeds two resistors of 10 kilohms in series; the output "
       "is taken across the lower one, and a load R L is joined across it. In the second, a source of 4.5 volts in "
       "series with 5.0 kilohms feeds the same load R L. With R L equal to 10 kilohms, both outputs are 3.0 volts.")


@figure("e2-01-thevenin-divider", size=(FULL, 2.0), panels=2, alt=ALT)
def thevenin_divider(a, b):
    # (a) the divider
    ph.battery(a, (0, 0.5), (0, 1.3), r"9.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 1.3), (0, 2.0), (1.0, 2.0)])
    ph.wire(a, [(0, 0.5), (0, 0), (2.4, 0)])
    ph.resistor(a, (1.0, 2.0), (1.0, 1.0), r"10\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.resistor(a, (1.0, 1.0), (1.0, 0.0), r"10\ \mathrm{k}\Omega", size=0.6, side=-1)
    ph.wire(a, [(1.0, 1.0), (2.4, 1.0)])
    ph.junction(a, (1.0, 1.0))
    ph.junction(a, (1.0, 0.0))
    terminal(a, (1.8, 1.0))
    terminal(a, (1.8, 0.0))
    ph.resistor(a, (2.4, 1.0), (2.4, 0.0), r"R_\mathrm{L}", size=0.6, side=1)
    ground(a, (1.0, 0.0))
    a.label((1.8, 1.0), r"3.0\ \mathrm{V}", pos="above", size="footnotesize", color="accent")
    a.caption = "the divider"
    # (b) the equivalent
    ph.battery(b, (0, 0.5), (0, 1.3), r"4.5\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(b, [(0, 1.3), (0, 2.0)])
    ph.resistor(b, (0, 2.0), (1.2, 2.0), r"5.0\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.wire(b, [(1.2, 2.0), (1.2, 1.0), (2.0, 1.0)])
    ph.wire(b, [(0, 0.5), (0, 0), (2.0, 0)])
    terminal(b, (1.2, 1.0))
    terminal(b, (1.2, 0.0))
    ph.resistor(b, (2.0, 1.0), (2.0, 0.0), r"R_\mathrm{L}", size=0.6, side=1)
    ground(b, (0.6, 0.0))
    b.label((1.2, 1.0), r"3.0\ \mathrm{V}", pos="above left", size="footnotesize", color="accent")
    b.caption = "the equivalent"
