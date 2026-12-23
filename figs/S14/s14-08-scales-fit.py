"""S14, Chapter 8, fig:trd-scales-fit (lab:trd-two-scales, SIMULATED). The reading of scale B against the reading of
scale A for all 75 pairs of readings of the three runs (LAB of _s14_08b), with the line of equal readings (accent).
The best line through the origin has the slope 0.995 and is not drawn: in this graph it lies on the line of equal
readings (0.2 N apart at 40 N, less than a dot).
"""

import numpy as np
from _s14_08b import LAB, LAB_ALL

from phb.figlib import figure
from phb.figlib import physics as ph

A = np.concatenate([r[2] for r in LAB])
B = np.concatenate([r[3] for r in LAB])
assert len(A) == 75 and f"{LAB_ALL[0]:.3f}" == "0.995"

ALT = ("A graph of the reading of scale B in newtons, from 0 to 40, against the reading of scale A in newtons, from "
       "0 to 40. Many dots lie along a straight line through the origin at 45 degrees, marked equal readings. The "
       "dots spread along the whole line, and each lies close to it.")


@figure("s14-08-scales-fit", size=(3.6, 2.6), aspect="auto", alt=ALT)
def scales_fit(c):
    f = ph.Frame(c, (0, 42), (0, 42), box=(0.0, 0.0, 2.2, 2.2))
    f.axes(r"F_\text{BA}", r"F_\text{AB}", "N", "N", xticks=[0, 10, 20, 30, 40], yticks=[0, 10, 20, 30, 40],
           over=(0.06, 0.08))
    f.curve(lambda x: x, 0, 42, color="accent")
    for a, b in zip(A, B):
        c.point(f(a, b), color="ink", r=1.5)
    c.text(f(36, 36), "equal readings", pos="below right", gap=6, color="accent")
