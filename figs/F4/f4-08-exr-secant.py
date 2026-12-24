"""F4, Chapter 8, fig:stl-exr-secant (exr:stl-secant). One step of the secant rule for the plain chain.

The miss X(1) against Lambda from 1.1 to 1.8 (accent), the shots at 1.2 and 1.7 (dots, misses 0.11543 and -0.10041),
and the straight line through them (dashed), which crosses zero at 1.4674 (asserted), a little to the right of the
eigenvalue 1.4458 (open dot).
"""

import numpy as np
from _f4_08b import LAM_PLAIN, miss

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LS = np.linspace(1.1, 1.8, 141)
MS = np.array([miss(q, 0.0, 100) for q in LS])
A, B = (1.2, miss(1.2)), (1.7, miss(1.7))
CROSS = A[0] - A[1] * (B[0] - A[0]) / (B[1] - A[1])
assert round(CROSS, 4) == 1.4674 and round(LAM_PLAIN[0], 4) == 1.4458

ALT = ("The miss against Lambda from 1.1 to 1.8: a highlighted curve falling gently from about 0.15 to minus 0.12, "
       "bent a little. Two dots on it at 1.2 and 1.7, joined by a dashed straight line that crosses the axis at "
       "1.4674, just to the right of the open dot at 1.4458 where the curve crosses.")


@figure("f4-08-exr-secant", size=(WIDE, 1.8), alt=ALT)
def exr_secant(c):
    f = ph.Frame(c, (1.1, 1.8), (-0.15, 0.2), box=(0, 0, 3.4, 1.5))
    f.axes("\\Lambda", "X(1)", "", "", xticks=[1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8], yticks=[-0.1, 0, 0.1, 0.2],
           xticklabels=["1.2", "1.3", "", "", "1.6", "1.7", "1.8"], grid=False, xat=0)
    f.curve((LS, MS), color="accent", width=style.CURVE)
    f.curve((np.array([1.12, 1.78]), A[1] + (np.array([1.12, 1.78]) - A[0]) * (B[1] - A[1]) / (B[0] - A[0])),
            color="ink", width=style.VECTOR, dash="dashed")
    f.point(*A, r=1.8)
    f.point(*B, r=1.8)
    f.point(CROSS, 0.0, r=1.6)
    c.point(f(LAM_PLAIN[0], 0.0), hollow=True, r=2.2)
    c.label(f(CROSS, 0.0), "1.4674", pos="above right", size="small", gap=3)
    c.label(f(LAM_PLAIN[0], 0.0), "1.4458", pos="below left", size="small", gap=3)
