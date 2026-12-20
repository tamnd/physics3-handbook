"""M2, Chapter 5, fig:chn-modes-n10. Modes 1, 2, 5 and 10 of a chain of ten masses: dots at the blocks,
u_j = sin(j n pi/11) (eq:chn-sine-shape), and the curve sin(n pi x/L), L = 11a. In mode 10 the curve crosses the axis
between each pair of blocks, and the dots lie on the dashed arches +-sin(pi x/L) of mode 1 with alternating sign
(sin(10 j pi/11) = -(-1)^j sin(j pi/11))."""

import math

import numpy as np

from _m2_05 import mode_panel
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four panels, modes 1, 2, 5 and 10 of a chain of ten masses between two walls, each with ten dots and a thin "
       "sine curve through them. Mode 1 is one arch, mode 2 one arch up and one down, mode 5 five half waves. In "
       "mode 10 the thin curve has ten half waves and crosses the axis between every two dots, and the dots lie "
       "alternately on a dashed arch above and its mirror below, the shape of mode 1.")

N = 10


@figure("m2-05-modes-n10", size=(FULL, 2.4), panels=4, cols=2, alt=ALT)
def modes_n10(*cs):
    L = N + 1
    for cv, n in zip(cs, (1, 2, 5, 10)):
        cv.view(-0.3, L + 0.3, -1.2, 1.2)
        f = ph.Frame(cv, (0, L), (-1.1, 1.1), box=(0, -1.1, L, 1.1))
        if n == 10:
            xs = np.linspace(0, L, 161)
            for sgn in (1, -1):
                f.curve((xs, sgn * np.sin(math.pi * xs / L)), color="muted", width=style.CTRL, dash="dashed")
        mode_panel(cv, f, N, n, r=2.0)
        cv.caption = f"mode {n}"
