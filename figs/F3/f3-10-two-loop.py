"""F3, Chapter 10, fig:mtx-two-loop. A circuit of two loops and its two loop equations as lines.

(a) The battery E1 = 9.0 V on the left (+ at the top) and the cell E2 = 1.5 V on the right (+ at the top, against
the clockwise loop current I2), with R1 = 1.0 kOhm, R2 = 2.0 kOhm and R3 = 3.0 kOhm. R3 is in the middle and carries
I1 - I2 downward. (b) The rows 4 I1 - 3 I2 = 9 and -3 I1 + 5 I2 = -1.5 of eq:mtx-two-loop as lines in the plane of
(I1, I2); they cross at (3.682, 1.909) mA (asserted in _f3_10).
"""

from _f3_10 import TWO_A, TWO_B, TWO_I, loop_mark

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A circuit of two rectangular loops side by side. The left side has a battery E1 with its "
       "plus terminal at the top, the top wire of the left loop has R1, the middle wire has R3, the top wire of the "
       "right loop has R2, and the right side has a cell E2 with its plus terminal at the top. Curved arrows in the "
       "accent colour mark the clockwise loop currents I1 and I2, and an arrow beside R3 shows I1 minus I2 going "
       "down. (b) A graph with I1 across and I2 up, in milliamperes. The equation of loop 1 is a steep line and "
       "the equation of loop 2 a flatter line. They cross at the point 3.68, 1.91.")


@figure("f3-10-two-loop", size=(FULL, 2.2), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def two_loop(a, b):
    ph.battery(a, (0, 0.6), (0, 1.4), r"\mathcal{E}_1", side=1)
    ph.wire(a, [(0, 1.4), (0, 2), (0.4, 2)])
    ph.resistor(a, (0.4, 2), (1.6, 2), "R_1", size=0.7)
    ph.wire(a, [(1.6, 2), (2.4, 2)])
    ph.resistor(a, (2.4, 2), (3.6, 2), "R_2", size=0.7)
    ph.wire(a, [(3.6, 2), (4, 2), (4, 1.4)])
    ph.battery(a, (4, 0.6), (4, 1.4), r"\mathcal{E}_2", side=-1)
    ph.wire(a, [(4, 0.6), (4, 0), (0, 0), (0, 0.6)])
    ph.wire(a, [(2, 2), (2, 1.5)])
    ph.resistor(a, (2, 1.5), (2, 0.5), "R_3", size=0.7, side=-1)
    ph.wire(a, [(2, 0.5), (2, 0)])
    ph.junction(a, (2, 2))
    ph.junction(a, (2, 0))
    ph.current(a, (2, 0.5), (2, 0.0), "I_1 - I_2", t=0.5, side=1, off=0.12)
    loop_mark(a, (1, 1), "I_1", r=0.32)
    loop_mark(a, (3, 1.1), "I_2", r=0.32)
    a.caption = "the circuit"

    f = ph.Frame(b, (0, 6), (-1, 4), box=(0, 0, 3.0, 2.4))
    f.axes("I_1", "I_2", "mA", "mA", xticks=range(0, 7), yticks=range(-1, 5), xat=0, yat=0)
    (p, q), (r, s) = TWO_A
    u, v = TWO_B
    f.curve(lambda x: (u - p * x) / q, 1.5, 6, color="ink", width=style.CURVE, label=r"\text{loop 1}", at=0.9,
            pos="left")
    f.curve(lambda x: (v - r * x) / s, 0, 6, color="muted", width=style.CURVE, label=r"\text{loop 2}", at=0.95,
            pos="below")
    f.point(*TWO_I, r"(3.68,\,1.91)", pos="right", color="accent", r=2.4)
    b.caption = "the two equations"
