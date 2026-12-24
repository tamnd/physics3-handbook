"""F4, Chapter 9, fig:lgd-lab-result. The sample of lab:lgd-home-field against the model, in Hanoi.

The sample readings of the lab (a sample made from the model, not a measurement): A (2.0, 36.7, -20.2), B (4.0,
-39.7, -20.0), C (4.2, 36.5, 29.6) microtesla give by eq:lgd-lab-flips X = (yA - yB)/2 = 38.2, Y = (xA - xB)/2 =
-1.0 and Z = (zC - zA)/2 = 24.9, so H = 38.21 and F = 45.61 (asserted). The model is at_place() of _f4_09b at the
epoch 2026.9, at 21.03 N, 105.85 E on the WGS84 ellipsoid: to degree 13, H = 38.79, Z = 24.17, F = 45.70; the dipole
only (degree 1), H = 29.05, Z = 12.03, F = 31.44 (asserted). One row each for H, Z and F against microtesla from 0 to
50: the sample is a dot with a bar of +-0.7, the model to degree 13 an accent diamond, the dipole an open circle.
"""

import math

from _f4_09b import at_epoch, at_place

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

A, B, C = (2.0, 36.7, -20.2), (4.0, -39.7, -20.0), (4.2, 36.5, 29.6)
X, Y, Z = (A[1] - B[1]) / 2, (A[0] - B[0]) / 2, (C[2] - A[2]) / 2
assert (round(X, 1), round(Y, 1), round(Z, 1)) == (38.2, -1.0, 24.9)
H = math.hypot(X, Y)
SAMPLE = {"H": H, "Z": Z, "F": math.hypot(H, Z)}
assert round(SAMPLE["H"], 2) == 38.21 and round(SAMPLE["F"], 2) == 45.61


def model(n):
    g, h = at_epoch(2026.9)
    x, y, z = at_place(g, h, 21.03, 105.85, 0.0, n)
    hh = math.hypot(x, y) / 1000
    return {"H": hh, "Z": z / 1000, "F": math.hypot(hh, z / 1000)}


FULLM, DIP = model(13), model(1)
assert [round(FULLM[k], 2) for k in "HZF"] == [38.79, 24.17, 45.70]
assert [round(DIP[k], 2) for k in "HZF"] == [29.05, 12.03, 31.44]
ROWS = {"H": 3, "Z": 2, "F": 1}

ALT = ("Three rows, H, Z and F, against the field from 0 to 50 microtesla. In each row the dot of the sample with "
       "its short bar sits on or next to the highlighted mark of the model: H near 38.2 against 38.8, Z near 24.9 "
       "against 24.2, F near 45.6 against 45.7. The open circles of the dipole by itself lie far to the left, near 29, "
       "12 and 31.")


@figure("f4-09-lab-result", size=(WIDE, 1.7), alt=ALT)
def result(c):
    f = ph.Frame(c, (0, 50), (0.4, 3.6), box=(0, 0, 3.2, 1.2))
    f.axes("B\\;(\\mu\\mathrm{T})", "", "", "", xticks=[0, 10, 20, 30, 40, 50], yticks=[1, 2, 3],
           yticklabels=["F", "Z", "H"], grid=False, xat=0.4)
    for k, y in ROWS.items():
        c.path([f(0, y), f(50, y)], color="light", width=style.GRID)
        c.point(f(DIP[k], y), color="ink", hollow=True, r=2.0)
        m = FULLM[k]
        c.path([f(m - 0.9, y), f(m, y + 0.17), f(m + 0.9, y), f(m, y - 0.17)], color="accent", closed=True,
               fill="accent", width=style.CTRL)
        s = SAMPLE[k]
        c.path([f(s - 0.7, y - 0.25), f(s - 0.7, y - 0.13)], color="ink", width=style.CTRL)
        c.path([f(s + 0.7, y - 0.25), f(s + 0.7, y - 0.13)], color="ink", width=style.CTRL)
        c.path([f(s - 0.7, y - 0.19), f(s + 0.7, y - 0.19)], color="ink", width=style.CTRL)
        c.point(f(s, y - 0.19), color="ink", r=1.6)
    c.text(f(DIP["H"], 3), "dipole", pos="above", size="small")
    c.text(f(FULLM["H"], 3.12), "model", pos="above", size="small")
    c.text(f(SAMPLE["H"], 3 - 0.19), "sample", pos="below left", size="small")
