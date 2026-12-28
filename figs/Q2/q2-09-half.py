"""Q2, Chapter 9, fig:spn-half. Four directions of a spin, and the arrows of their states with half of the angle.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import ket, spin  # noqa: E402

ALT = ("Two rows with four pictures each. In the upper row an arrow in a circle points up, then 60, 120 and 180 degrees away "
       "from up, so the last one points down. In the lower row an arrow in a quarter of a circle has the axes plus z upwards and minus z "
       "to the right. It points up, then 30, 60 and 90 degrees away from up, so the last one points to the right. Dashed "
       "lines mark its two components.")


@figure("q2-09-half", size=(FULL, 3.2), alt=ALT)
def half(c):
    for i, t in enumerate((0, 60, 120, 180)):
        x, u = 3.2 * i, math.radians(t)
        c.circle((x, 0), 0.95, color="light", width=style.AXIS)
        c.arrow((x, 0), (x + 0.95 * math.sin(u), 0.95 * math.cos(u)), color="ink", width=style.CURVE)
        c.label((x, -0.95), rf"\theta = {t}°".replace("°", r"^\circ"), pos="below", size="footnotesize", gap=4)
        s, r, q = spin(t), 1.45, (x - 0.65, -3.6)
        c.arrow(q, (q[0] + r + 0.35, q[1]), color="muted", width=style.AXIS)
        c.arrow(q, (q[0], q[1] + r + 0.35), color="muted", width=style.AXIS)
        c.path([(q[0] + r * math.sin(k * math.pi / 60), q[1] + r * math.cos(k * math.pi / 60)) for k in range(31)], color="light",
               width=style.AXIS)
        e = (q[0] + r * s[1].real, q[1] + r * s[0])
        if 0 < t < 180:
            c.segment(e, (e[0], q[1]), color="muted", width=style.CTRL, dash="dashed")
            c.segment(e, (q[0], e[1]), color="muted", width=style.CTRL, dash="dashed")
        c.arrow(q, e, color="accent", width=style.CURVE)
        c.label((q[0], q[1] + r + 0.35), ket("+z"), pos="above", size="footnotesize", gap=2)
        c.label((q[0] + r + 0.35, q[1]), ket("-z"), pos="below", size="footnotesize", gap=4)
    c.view(-1.25, 11.0, -4.25, 1.05)
