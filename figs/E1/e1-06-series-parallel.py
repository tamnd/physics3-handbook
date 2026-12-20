"""E1, Chapter 6, fig:cur-series-parallel. Two resistors in series and in parallel.

(a) In series the same current I goes through R1 and R2, and the voltages V1 and V2 add: R_eq = R1 + R2. (b) In
parallel R1 and R2 have the same voltage, and the currents I1 and I2 add to I: 1/R_eq = 1/R1 + 1/R2.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two circuits, each with a battery on the left. In the first, two resistors R1 and R2 sit one after the "
       "other in the top wire, so the one current I goes through both; the voltages V1 and V2 across them add up. "
       "In the second, two resistors R1 and R2 stand side by side between the top wire and the bottom wire, each "
       "across the battery; the current I from the battery splits into I1 and I2.")


@figure("e1-06-series-parallel", size=(FULL, 1.8), panels=2, alt=ALT)
def series_parallel(a, b):
    # (a) series
    ph.battery(a, (0, 0.3), (0, 1.1), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 1.1), (0, 1.4), (0.4, 1.4)])
    ph.resistor(a, (0.4, 1.4), (1.4, 1.4), "R_1", size=0.7, side=1)
    ph.resistor(a, (1.6, 1.4), (2.6, 1.4), "R_2", size=0.7, side=1)
    ph.wire(a, [(1.4, 1.4), (1.6, 1.4)])
    ph.wire(a, [(2.6, 1.4), (2.9, 1.4), (2.9, 0.0), (0, 0.0), (0, 0.3)])
    ph.current(a, (2.9, 1.4), (2.9, 0.0), "I", t=0.5, side=1)
    a.label((0.9, 1.15), "V_1", pos="below", size="footnotesize")
    a.label((2.1, 1.15), "V_2", pos="below", size="footnotesize")
    a.label((1.45, -0.3), r"R_\text{eq} = R_1 + R_2", pos="below")
    a.caption = "series"
    # (b) parallel
    ph.battery(b, (0, 0.3), (0, 1.1), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(b, [(0, 1.1), (0, 1.4), (2.6, 1.4), (2.6, 1.2)])
    ph.wire(b, [(0, 0.3), (0, 0.0), (2.6, 0.0), (2.6, 0.2)])
    ph.wire(b, [(1.3, 1.4), (1.3, 1.2)])
    ph.wire(b, [(1.3, 0.0), (1.3, 0.2)])
    ph.resistor(b, (1.3, 1.2), (1.3, 0.2), "R_1", size=0.7, side=-1)
    ph.resistor(b, (2.6, 1.2), (2.6, 0.2), "R_2", size=0.7, side=-1)
    ph.junction(b, (1.3, 1.4))
    ph.junction(b, (1.3, 0.0))
    ph.current(b, (0.2, 1.4), (1.2, 1.4), "I", t=0.5, side=1)
    ph.current(b, (1.3, 1.2), (1.3, 0.2), "I_1", t=0.5, side=1, off=0.3)
    ph.current(b, (2.6, 1.2), (2.6, 0.2), "I_2", t=0.5, side=1, off=0.3)
    b.label((1.3, -0.3), r"1/R_\text{eq} = 1/R_1 + 1/R_2", pos="below")
    b.caption = "parallel"
