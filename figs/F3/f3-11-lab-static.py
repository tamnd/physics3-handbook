"""F3, Chapter 11, fig:eig-lab-static. The simulated static pull of @lab:eig-tower: the shift of each storey against the pull.

The readings come from _f3_11 (seed 2032): the pull F = 0.981 to 4.905 N on the top floor; the floor shifts read from
a photo to 0.1 mm; the storey shifts d1 = x1, d2 = x2 - x1, d3 = x3 - x2. Asserted: the table of the text (the five
loads and the fifteen floor shifts), and the slopes of the lines through the origin by least squares, k1 = 797(16),
k2 = 804(20) and k3 = 803(24) N/m. The points of the three storeys are drawn in the series colours 1, 2 and 3, with
the three fitted lines d = F/k; storeys 2 and 3 are set off a little to the right so that the points do not hide
each other.
"""

import numpy as np
from _f3_11 import LAB

from phb.figlib import figure, style
from phb.figlib import physics as ph

F, XR, D = LAB["F"], LAB["xr"], LAB["d"] * 1000
TABLE = [[1.2, 2.2, 3.8], [2.8, 4.9, 7.0], [3.6, 7.4, 11.2], [4.9, 9.9, 14.9], [6.1, 12.2, 18.2]]
assert np.allclose(XR, TABLE) and np.allclose(np.round(F, 3), [0.981, 1.962, 2.943, 3.924, 4.905])
K, UK = LAB["k"], LAB["uk"]
assert [round(float(v)) for v in K] == [797, 804, 803] and [round(float(v)) for v in UK] == [16, 20, 24]
assert np.allclose(D[:, 0], XR[:, 0]) and D.max() < 6.5 and D.min() > 0.9

ALT = ("Simulated readings. A graph of the shift of each storey, in millimetres from 0 to 7, against the pull on the "
       "top floor, in newtons from 0 to 5. Five points for each of the three storeys, in three colours, lie close to "
       "three almost equal straight lines through the origin; at 4.9 newtons each storey has shifted about 6 "
       "millimetres. The labels give the slopes as stiffnesses: storey 1, 797(16) newtons per metre; storey 2, "
       "804(20); storey 3, 803(24).")

COLS = ["series1", "series2", "series3"]


@figure("f3-11-lab-static", size=(3.7, 2.6), alt=ALT)
def lab_static(a):
    f = ph.Frame(a, (0, 5.5), (0, 7.0), box=(0, 0, 3.4, 2.4))
    f.axes("F", "d", "N", "mm", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 2, 4, 6], grid=False, over=0.15)
    for i, col in enumerate(COLS):
        f.curve(lambda x, i=i: x / K[i] * 1000, 0, 5.3, color=col, width=style.CONSTR)
        for x, y in zip(F, D[:, i]):
            f.point(x + 0.06 * i, y, color=col, r=1.6, hollow=(i == 1))
        a.text(f(0.25, 6.6 - 0.75 * i), f"storey {i + 1}: $k$ = {K[i]:.0f}({UK[i]:.0f}) N/m", pos="right",
                color=col, size="footnotesize")
