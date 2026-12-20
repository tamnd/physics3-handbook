"""E1, Chapter 9, fig:mmt-exr-two-state (exr:mmt-two-state). The mean moment along the field in the two-state model,
<m_z>/m = tanh x with x = mB/(k_B T), and Curie's law, the straight line <m_z>/m = x, for x from 0 to 3. The mark is
x = 1.68, the value for one Bohr magneton at 5 T and 2 K (assert); there tanh x = 0.933."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import MAIN, figure

MUB, KB = 9.2740100657e-24, 1.380649e-23
X2 = MUB * 5.0 / (KB * 2.0)
assert abs(X2 - 1.68) < 0.005 and abs(np.tanh(X2) - 0.933) < 0.001

ALT = ("Two curves of the mean moment along the field, as a fraction of the moment, against x from 0 to 3. The "
       "straight line x rises without limit and leaves the top of the graph at x = 2. The curve tanh x follows "
       "the line near the origin, then bends over and approaches 1. A dot marks x = 1.68 on each curve.")


@figure("e1-09-exr-two-state", size=(MAIN, 2.2), alt=ALT)
def two_state(c):
    f = Frame(c, (0, 3), (0, 2), (0, 0, 3.0, 1.7))
    f.axes(r"x", r"\langle m_z\rangle/m", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1, 1.5, 2), nd=1)
    x = np.linspace(0, 3, 200)
    f.curve(x[x <= 2], x[x <= 2], color="ink", dash="dashed")
    f.curve(x, np.tanh(x), color="accent")
    f.hline(1.0, color="muted", dash="dashed")
    c.label(f(1.9, 1.9), r"x", pos="left")
    c.label(f(2.6, np.tanh(2.6)), r"\tanh x", pos="below", color="accent")
    for y in (X2, np.tanh(X2)):
        f.mark(X2, y)
    f.vline(X2, color="muted", dash="dashed", y0=0, y1=X2)
    c.label(f(X2, 0), r"1.68", pos="above right")
