"""Q2, Chapter 5, fig:brk-shadow. A photon at 70 degrees and three films: the shadow of the state on the axis of the film.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import inner, ket  # noqa: E402

ALT = ("Three pictures with the same black arrow of length 1, which points up at 70 degrees. A grey line is the "
       "axis of the film. Picture a, film at 30 degrees: a thick red shadow 0.77 long lies on the axis. Picture "
       "b, film at minus 20 degrees: the axis is at a right angle to the arrow, and there is no shadow. Picture "
       "c, film at 120 degrees: the axis leans to the left, and the shadow is 0.64 long.")


@figure("q2-05-shadow", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def shadow(*cs):
    tip = ket(70)
    for c, t, val in zip(cs, (30, -20, 120), (0.766, 0.0, 0.643)):
        u, v = ket(t)
        k = inner((u, v), tip).real
        assert abs(k - val) < 0.0005
        c.segment((-0.3 * u, -0.3 * v), (1.12 * u, 1.12 * v), color="muted", width=style.AXIS)
        if k > 0.1:
            c.segment((0, 0), (k * u, k * v), color="accent", width=2.0)
            c.segment((k * u, k * v), tip, color="muted", dash="dashed", width=style.CTRL)
            c.right_angle((k * u, k * v), (0, 0), tip)
            c.label((k * u / 2, k * v / 2), f"{k:.2f}", pos="below right" if u > 0 else "below left", size="footnotesize")
        else:
            c.right_angle((0, 0), (u, v), tip)
        c.arrow((0, 0), tip, color="ink", width=style.CURVE)
        c.label((1.12 * u, 1.12 * v), rf"{t}^\circ", pos="right" if u > 0 else "above", size="footnotesize")
        c.label(tip, r"70^\circ", pos="above", size="footnotesize")
        c.view(-0.8, 1.35, -0.45, 1.2)
        c.caption = rf"$\theta = {t}^\circ$"
