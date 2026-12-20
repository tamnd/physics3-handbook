"""M2, Chapter 8, fig:stw-pluck-motion. A pluck at d = L/5 (h = 1) at t = k T_1/8, k = 0..7, from eq:stw-pluck-motion
with 400 modes (accent), on the shape at the release (grey). t in units of L/v, so T_1 = 2. The program checks the
series against d'Alembert's two running shapes."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import dalembert, ends, pluck, pluck_b, rest, series

ALT = ("Eight small pictures of a string plucked at one fifth of its length, an eighth of a period apart, each with "
       "the shape at the release in grey. The corner splits into two corners joined by a flat piece. One corner "
       "reaches the near end, reflects and comes back below the line, while the other runs across the string. At "
       "half a period the string is the triangle turned upside down and reversed, and the corners then run back "
       "until the shape returns.")

LABELS = ["0", "T_1/8", "T_1/4", "3T_1/8", "T_1/2", "5T_1/8", "3T_1/4", "7T_1/8"]


@figure("m2-08-pluck-motion", size=(FULL, 3.0), panels=8, cols=4, alt=ALT)
def pluck_motion(*cs):
    xs = np.linspace(0, 1, 801)
    b = pluck_b(np.arange(1, 401), 0.2)
    f = lambda x: pluck(x, 0.2)
    for k, c in enumerate(cs):
        t = k / 4
        fr = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, 0, 2.4, 1.4))
        rest(c, fr)
        ends(c, fr, -1.1, 1.1)
        fr.curve((xs, f(xs)), color="muted", width=style.VECTOR)
        y = series(xs, b, t)
        assert np.max(np.abs(y - dalembert(f, xs, t))) < 5e-3
        fr.curve((xs, y), color="accent", width=style.CURVE)
        c.caption = f"$t = {LABELS[k]}$"
