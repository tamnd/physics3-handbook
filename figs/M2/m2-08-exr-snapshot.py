"""M2, Chapter 8, fig:stw-exr-snapshot (exr:stw-snapshot). A string 1.00 m long in its mode 4, at two times half a
period apart (ink and grey), with small ticks every 10 cm. The mode is for the reader to find."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import ends, rest

ALT = ("A string one metre long held at both ends, drawn at two times half a period apart. The two curves are "
       "mirror images of each other and cross the line of rest at the ends and at three points between, making four "
       "equal loops. Small ticks every 10 centimetres run along the line of rest.")


@figure("m2-08-exr-snapshot", size=(FULL, 1.5), alt=ALT)
def exr_snapshot(c):
    xs = np.linspace(0, 1, 401)
    fr = ph.Frame(c, (0, 1), (-1.2, 1.2), box=(0, 0, 8, 1.8))
    rest(c, fr)
    ends(c, fr, -1.2, 1.2)
    y = 0.9 * np.sin(4 * np.pi * xs)
    fr.curve((xs, y), color="ink", width=style.CURVE)
    fr.curve((xs, -y), color="muted", width=style.VECTOR)
    for k in range(11):
        c.path([fr(k / 10, -0.08), fr(k / 10, 0.08)], color="mutedtext", width=style.AXIS)
    c.label(fr(0, -1.2), "0", pos="below", size="footnotesize")
    c.label(fr(1, -1.2), "1.00\\ \\mathrm{m}", pos="below", size="footnotesize")
