"""Q1, Chapter 5, fig:xry-pair. A scheme of pair production near a nucleus in a magnetic field that points into the
page: the photon leaves no track, and the positron (up) and the electron (down) bend in opposite senses."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import wavy  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

ALT = ("A wavy arrow labelled photon comes from the left to a dot labelled nucleus. From the dot two curved tracks go "
       "to the right. The upper track, labelled e plus, bends upwards, and the lower track, labelled e minus, bends "
       "downwards. A small circle with a cross in the upper right is labelled B.")

R = 2.6                         # the radius of both tracks in the drawing


def track(s: int, a1: float = 70.0, n: int = 40):
    """A track that starts at the origin along +x and bends up (s = 1) or down (s = -1) on a circle of radius R."""
    return [(R * math.sin(math.radians(a1 * k / n)), s * R * (1 - math.cos(math.radians(a1 * k / n))))
            for k in range(n + 1)]


@figure("q1-05-pair", size=(WIDE, 2.2), alt=ALT)
def pair(c):
    wavy(c, (-3.2, 0.0), (-0.12, 0.0), width=style.VECTOR)
    c.text((-1.7, 0.1), "photon", pos="above", gap=6)
    c.point((0.0, 0.0), r=2.4, color="ink")
    c.text((0.0, 0.0), "nucleus", pos="below left", gap=7)
    for s, name in ((1, r"\mathrm{e}^+"), (-1, r"\mathrm{e}^-")):
        p = track(s)
        c.path(p[:-2], color="ink", width=style.VECTOR)
        c.arrow(p[-3], p[-1], color="ink", width=style.VECTOR)
        c.label(p[-1], name, pos="right", gap=4)
    c.circle((3.6, 1.6), 0.18, color="ink", width=style.CTRL)
    c.segment((3.6 - 0.127, 1.6 - 0.127), (3.6 + 0.127, 1.6 + 0.127), color="ink", width=style.CTRL)
    c.segment((3.6 - 0.127, 1.6 + 0.127), (3.6 + 0.127, 1.6 - 0.127), color="ink", width=style.CTRL)
    c.label((3.6, 1.6), "B", pos="right", gap=7)
