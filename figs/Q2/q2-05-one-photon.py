"""Q2, Chapter 5, fig:brk-one-photon. The arrow of a photon at 60 degrees and a film with its axis at 20 degrees: the shadow
on the axis, the rest, and the new arrow behind the film.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket  # noqa: E402

ALT = ("Two pictures with a grey line, the axis of the film, that rises gently to the right. Picture a: a black "
       "arrow of length 1 rises steeply. A thick red piece on the axis, from the start of the arrow to the foot "
       "under its tip, is labelled cosine theta. A dashed line at a right angle to the axis goes from this foot "
       "to the tip and is labelled sine theta. The angle between axis and arrow is theta. Picture b: a red arrow "
       "of length 1 lies on the axis, and the old arrow is drawn dashed in grey.")


@figure("q2-05-one-photon", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def one_photon(a, b):
    (u, v), (p, q) = ket(20), ket(60)
    k = math.cos(math.radians(40))
    foot = (k * u, k * v)
    for c in (a, b):
        c.segment((-0.35 * u, -0.35 * v), (1.3 * u, 1.3 * v), color="muted", width=style.AXIS)
        c.text((1.08 * u, 1.08 * v), "axis of the film", pos="below right", size="footnotesize", gap=5)
        c.view(-0.4, 1.75, -0.2, 0.98)
    a.segment((0, 0), foot, color="accent", width=2.0)
    a.segment(foot, (p, q), color="ink", dash="dashed", width=style.VECTOR)
    a.arrow((0, 0), (p, q), color="ink", width=style.CURVE)
    a.right_angle(foot, (0, 0), (p, q))
    a.angle((0, 0), foot, (p, q), label=r"\theta", r=15)
    a.label((foot[0] / 2, foot[1] / 2), r"\cos\theta", pos="below right", size="footnotesize")
    a.label(((foot[0] + p) / 2, (foot[1] + q) / 2), r"\sin\theta", pos="right", size="footnotesize", gap=5)
    a.label((p / 2, q / 2), "1", pos="above left", size="footnotesize")
    b.arrow((0, 0), (p, q), color="muted", width=style.VECTOR, dash="dashed")
    b.arrow((0, 0), (u, v), color="accent", width=style.CURVE)
    b.label((u / 2, v / 2), "1", pos="below right", size="footnotesize")
    a.caption, b.caption = "at the film", "behind the film"
