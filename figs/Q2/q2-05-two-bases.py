"""Q2, Chapter 5, fig:brk-two-bases. The state (0.6, 0.8) and its shadows on two pairs of axes, the second pair turned by 45
degrees.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, turned  # noqa: E402

ALT = ("Two pictures with the same red arrow of length 1, which points up to the right at 53 degrees. Picture a: "
       "a horizontal axis H and a vertical axis V. Dashed lines lead from the tip to the axes, at 0.6 and at "
       "0.8. Picture b: the axes are turned by 45 degrees. The arrow lies close to the first axis. The dashed "
       "lines meet the axes at 0.99 and at 0.14.")
PLACES = {0: ("below", "left"), 45: ("below right", "below left")}


@figure("q2-05-two-bases", size=(FULL, 2.35), panels=2, share=True, alt=ALT)
def two_bases(a, b):
    tip = (0.6, 0.8)
    for c, t, names, vals in ((a, 0, (r"\lvert\mathrm{H}\rangle", r"\lvert\mathrm{V}\rangle"), ("0.6", "0.8")),
                              (b, 45, (r"\lvert 45^\circ\rangle", r"\lvert 135^\circ\rangle"), ("0.99", "0.14"))):
        parts = turned(tip, t)
        for s, k, name, val, side in zip((t, t + 90), parts, names, vals, PLACES[t]):
            u, v = ket(s)
            assert abs(k.real - float(val)) < 0.005
            c.arrow((-0.15 * u, -0.15 * v), (1.18 * u, 1.18 * v), color="ink", width=style.AXIS)
            c.label((1.18 * u, 1.18 * v), name, pos="right" if u > 0.1 else "above", size="footnotesize", gap=3)
            c.segment((k.real * u, k.real * v), tip, color="muted", dash="dashed", width=style.CTRL)
            c.point((k.real * u, k.real * v))
            c.label((k.real * u, k.real * v), val, pos=side, size="footnotesize", gap=3)
        c.arrow((0, 0), tip, color="accent", width=style.CURVE)
        c.view(-1.0, 1.6, -0.25, 1.35)
    a.caption, b.caption = "your axes", "the axes of your friend"
