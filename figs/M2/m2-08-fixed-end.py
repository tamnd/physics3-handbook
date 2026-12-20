"""M2, Chapter 8, fig:stw-fixed-end. A string tied to a wall at x = 0. The incident wave A cos(w t + k x) (accent,
moving left), the reflected wave -A cos(w t - k x) (grey dashed, moving right) and their sum -2A sin(k x) sin(w t)
(ink), at w t = pi/4, pi/2 and 3 pi/4. x in wavelengths from 0 to 1.5. The zeros of the sum are open circles."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _m2_08 import node, rest

K = 2 * np.pi
LAB = ["\\omega t = \\pi/4", "\\pi/2", "3\\pi/4"]

ALT = ("Three rows, each a later time. A wall stands at the left end of a string. In each row a wave coming from "
       "the right, a reflected wave going back to the right upside down, and their sum are drawn. The sum is zero at "
       "the wall in every row, and also at half a wavelength and at one wavelength from the wall.")


@figure("m2-08-fixed-end", size=(WIDE, 2.8), alt=ALT)
def fixed_end(c):
    xs = np.linspace(0, 1.5, 451)
    for i in range(3):
        wt = (i + 1) * np.pi / 4
        y0 = -i * 1.5
        fr = ph.Frame(c, (0, 1.5), (-2.1, 2.1), box=(0, y0 - 0.6, 6, y0 + 0.6))
        yi, yr = np.cos(wt + K * xs), -np.cos(wt - K * xs)
        assert np.allclose(yi + yr, -2 * np.sin(K * xs) * np.sin(wt))
        rest(c, fr, 0, 1.5)
        ph.wall(c, 0, y0 - 0.6, y0 + 0.6, side="left")
        fr.curve((xs, yi), color="accent", width=style.VECTOR)
        fr.curve((xs, yr), color="muted", width=style.VECTOR, dash="dashed")
        fr.curve((xs, yi + yr), color="ink", width=style.CURVE)
        for xn in (0, 0.5, 1.0, 1.5):
            node(c, fr(xn, 0))
        c.label(fr(1.5, 0), LAB[i], pos="right", gap=8)
    fr = ph.Frame(c, (0, 1.5), (-2.1, 2.1), box=(0, 0.75, 6, 1.95))
    c.arrow(fr(1.4, 0), fr(1.15, 0), color="accent", width=style.VECTOR)
    c.text(fr(1.275, 0), "incident", pos="above", color="accent", size="small", gap=4)
    c.arrow(fr(0.3, 0), fr(0.55, 0), color="muted", width=style.VECTOR)
    c.text(fr(0.425, 0), "reflected", pos="above", color="mutedtext", size="small", gap=4)
