"""Q1, Chapter 5, fig:xry-momentum-triangle. The conservation of momentum in the Compton collision as a triangle,
p = p' + p_e, drawn to scale for theta = 60 degrees and a photon of 17.4 keV. The law of cosines in this triangle is
eq:xry-c-momentum."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import HC, compton  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

ALT = ("A triangle of three arrows. A long horizontal arrow labelled p points to the right. From its tail a second "
       "arrow labelled p prime points up to the right at an angle theta above it, almost as long as p. A third "
       "arrow labelled p e goes from the tip of p prime to the tip of p and closes the triangle. The angle theta is "
       "marked between p and p prime at their common tail.")

TH = 60.0
LAM = HC / 17.4
RATIO = LAM / compton(LAM, TH)
L = 3.6
Q = (L * RATIO * math.cos(math.radians(TH)), L * RATIO * math.sin(math.radians(TH)))


@figure("q1-05-momentum-triangle", size=(WIDE, 2.4), alt=ALT)
def momentum_triangle(c):
    o, p = (0.0, 0.0), (L, 0.0)
    c.arrow(o, p, color="accent", width=style.VECTOR)
    c.label((L / 2, 0.0), r"\mathbf{p}", pos="below", gap=4)
    c.arrow(o, Q, color="accent", width=style.VECTOR)
    c.label((Q[0] / 2, Q[1] / 2), r"\mathbf{p}'", pos="above left", gap=3)
    c.arrow(Q, p, color="ink", width=style.VECTOR)
    c.label(((Q[0] + L) / 2, Q[1] / 2), r"\mathbf{p}_\mathrm{e}", pos="above right", gap=3)
    c.angle(o, (1.0, 0.0), Q, r=34, label=r"\theta")
