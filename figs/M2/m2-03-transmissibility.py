"""M2, Chapter 3, fig:rsn-transmissibility. The fraction of a shaking that passes through a spring and a dashpot.

T = sqrt(1 + u^2/Q^2)/sqrt((1 - u^2)^2 + u^2/Q^2) (@eq:rsn-transmissibility) on a logarithmic scale, u from 0 to 4,
for Q = 1, 2, 5 and 10. Every curve passes T = 1 at u = sqrt 2. Above sqrt 2 (shaded) the mount isolates, T < 1, and
the curves with more damping lie higher: at u = 3, T = 0.370, 0.221, 0.145 and 0.130; at u = 5 (off the graph)
0.208, 0.112, 0.0589 and 0.0466. At u = 1, T = 1.41, 2.24, 5.10 and 10.05.
"""

import math

import numpy as np
from _m2_03 import transmission

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

QS4 = (1, 2, 5, 10)
U = np.concatenate([np.linspace(0.0, 0.9, 200), np.linspace(0.9, 1.1, 600), np.linspace(1.1, 4.0, 400)])
assert all(abs(float(transmission(math.sqrt(2), q)) - 1) < 1e-12 for q in QS4)
assert [round(float(transmission(3, q)), 3) for q in QS4] == [0.370, 0.221, 0.145, 0.130]
assert [round(float(transmission(5, q)), 4) for q in QS4] == [0.2080, 0.1116, 0.0589, 0.0466]

ALT = ("A graph of the transmitted fraction on a logarithmic scale from 0.05 to 20 against the drive frequency over"
       " the natural frequency from 0 to 4, for Q equal to 1, 2, 5 and 10. All curves start at 1, rise to a peak "
       "near 1 that is higher for larger Q, and all pass through 1 again at the square root of 2. Beyond that "
       "point, in a shaded region marked isolation, all curves fall below 1, and the curve with Q equal to 1 lies "
       "highest while the curve with Q equal to 10 lies lowest.")


@figure("m2-03-transmissibility", size=(FULL, 2.7), alt=ALT)
def transmissibility(c):
    y0, y1 = math.log10(0.05), math.log10(20)
    f = ph.Frame(c, (0, 4), (y0, y1), box=(0, 0, 8.4, 3.4))
    c.region([f(math.sqrt(2), y0), f(4, y0), f(4, y1), f(math.sqrt(2), y1)], color="series1", k=0.88)
    f.axes(r"\omega/\omega_0", r"T", xticks=[0, 1, 2, 3, 4], yticks=[math.log10(0.1), 0, 1],
           yticklabels=["0.1", "1", "10"], over=0.2)
    c.segment(f(0, 0), f(4, 0), color="muted", width=style.CTRL, dash="dashed")
    for i, q in enumerate(QS4):
        col = f"series{i + 1}"
        f.curve((U, np.log10(transmission(U, q))), color=col)
        c.segment(f(2.95, 0.95 - 0.16 * i), f(3.15, 0.95 - 0.16 * i), color=col, width=style.CURVE)
        c.label(f(3.15, 0.95 - 0.16 * i), rf"Q = {q}", pos="right", color=col, gap=3)
    f.point(math.sqrt(2), 0, color="ink", r=2.0)
    c.label(f(math.sqrt(2), 0), r"\sqrt{2}", pos="above right")
    c.text(f(2.2, math.log10(0.07)), "isolation", pos="right", color="series1")
