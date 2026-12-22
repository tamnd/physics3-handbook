"""T1, Chapter 2, fig:gas-exr-cycle. A path of a fixed amount of gas on the p-V diagram.

For exr:gas-cycle: A at 100 kPa and 2.0 L, B at 100 kPa and 1.0 L, C at 200 kPa and 1.0 L; from A to B at a fixed
pressure, from B to C at a fixed volume, and from C back to A along the isotherm p V = 200 J. Arrows mark the
direction. Asserted: p V is 200 J at A and at C.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PA, PB, PC = (2.0, 100.0), (1.0, 100.0), (1.0, 200.0)
assert PA[0] * PA[1] == PC[0] * PC[1] == 200.0

ALT = ("A graph of pressure in kilopascals, from 0 to 250, against volume in litres, from 0 to 2.5. A closed path of "
       "three parts: from A at 2.0 litres and 100 kilopascals left along a level line to B at 1.0 litres, up along "
       "an upright line to C at 200 kilopascals, and back down to A along a falling curve.")


@figure("t1-02-exr-cycle", size=(WIDE, 2.4), alt=ALT)
def exr_cycle(c):
    f = ph.Frame(c, (0, 2.5), (0, 250), box=(0, 0, 3.2, 2.0))
    f.axes("V", "p", "L", "kPa", xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[0, 50, 100, 150, 200, 250],
           xticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"], over=0.15)
    c.path([f(*PA), f(*PB), f(*PC)], color="accent", width=style.CURVE)
    f.curve(lambda v: 200.0 / v, 1.0, 2.0, color="accent", width=style.CURVE)
    c.arrow(f(1.6, 100), f(1.4, 100), color="accent", width=style.CURVE)
    c.arrow(f(1.0, 140), f(1.0, 160), color="accent", width=style.CURVE)
    c.arrow(f(1.45, 200 / 1.45), f(1.55, 200 / 1.55), color="accent", width=style.CURVE)
    for (v, p), name, pos in ((PA, "A", "below right"), (PB, "B", "below left"), (PC, "C", "above right")):
        f.point(v, p, color="ink", r=2.4)
        c.label(f(v, p), name, pos=pos, gap=3)
