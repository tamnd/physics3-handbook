"""M2, Chapter 8, fig:stw-two-waves. y_1 = A cos(w t - k x) (accent, moving right), y_2 = A cos(w t + k x) (grey
dashed, moving left) and their sum 2A cos(k x) cos(w t) (ink), at w t = 0, pi/4, pi/2, 3 pi/4 and pi. x in
wavelengths from 0 to 2. The nodes of the sum, at x = 1/4, 3/4, 5/4, 7/4, are open circles."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import node, rest

K = 2 * np.pi
LAB = ["t = 0", "T/8", "T/4", "3T/8", "T/2"]

ALT = ("Five rows, one under the other, each an eighth of a period later than the row above. In each row a wave "
       "moving right and a wave moving left, of the same size, are drawn with their sum. The crests of the two waves "
       "move in opposite directions from row to row. The sum keeps the same shape, growing and shrinking: it is "
       "twice as tall as each wave in the first row, flat in the middle row, and upside down in the last row. It "
       "stays at zero at the same four points in every row, marked with open circles.")


@figure("m2-08-two-waves", size=(FULL, 3.5), alt=ALT)
def two_waves(c):
    xs = np.linspace(0, 2, 601)
    for i in range(5):
        wt = i * np.pi / 4
        y0 = -i * 1.55
        fr = ph.Frame(c, (0, 2), (-2.1, 2.1), box=(0, y0 - 0.65, 8, y0 + 0.65))
        y1, y2 = np.cos(wt - K * xs), np.cos(wt + K * xs)
        tot = y1 + y2
        assert np.allclose(tot, 2 * np.cos(K * xs) * np.cos(wt))
        rest(c, fr, 0, 2)
        fr.curve((xs, y1), color="accent", width=style.VECTOR)
        fr.curve((xs, y2), color="muted", width=style.VECTOR, dash="dashed")
        fr.curve((xs, tot), color="ink", width=style.CURVE)
        for xn in (0.25, 0.75, 1.25, 1.75):
            assert abs(2 * np.cos(K * xn) * np.cos(wt)) < 1e-12
            node(c, fr(xn, 0))
        c.label(fr(2, 0), LAB[i], pos="right", gap=8)
    fr = ph.Frame(c, (0, 2), (-2.1, 2.1), box=(0, 0.95, 8, 2.25))
    c.arrow(fr(0.05, 0), fr(0.3, 0), color="accent", width=style.VECTOR, label="y_1", pos="above")
    c.arrow(fr(1.95, 0), fr(1.7, 0), color="muted", width=style.VECTOR, label="y_2", pos="above")
