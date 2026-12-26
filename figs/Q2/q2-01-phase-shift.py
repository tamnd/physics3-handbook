"""Q2, Chapter 1, fig:wfn-phase-shift. The pattern of two slits when the wave of slit 2 gets the extra phase 0, pi/2 or
pi (eq:wfn-shifted), over the envelope 4 P_1. The bright stripe of the centre moves by phi/(2 pi) of GAP, asserted.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import GAP, both, one  # noqa: E402

ALT = ("Three curves one above the other, each the count behind two slits against the angle from minus 0.6 to 0.6 "
       "mrad, under the same dashed hump. In the top curve the extra phase is 0 and a bright stripe sits on the "
       "dotted centre line. In the middle curve it is pi over 2 and all stripes have moved to the left by a quarter "
       "of their distance. In the bottom curve it is pi and a dark place sits on the centre line.")
ROWS = [(0.0, r"\varphi = 0"), (math.pi / 2, r"\varphi = \pi/2"), (math.pi, r"\varphi = \pi")]
for phi, _ in ROWS:
    assert abs(both(-phi / (2 * math.pi) * GAP, phi) - 4 * one(phi / (2 * math.pi) * GAP)) < 1e-9


@figure("q2-01-phase-shift", size=(WIDE, 3.2), alt=ALT)
def phase_shift(c):
    for k, (phi, name) in enumerate(ROWS):
        y = 2.25 * (2 - k)
        g = ph.Frame(c, (-0.6, 0.6), (0, 4), box=(0, y, 8.0, y + 1.7))
        if k == 2:
            g.axes(r"\theta", "", "mrad", "", xticks=[-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6], yticks=[], over=(0.04, 0.0))
        else:
            c.segment(g(-0.6, 0), g(0.6, 0), color="ink", width=style.AXIS)
        g.curve(lambda t: 4 * one(t), color="muted", dash="dashed", width=style.VECTOR)
        g.curve(lambda t, phi=phi: both(t, phi), n=500, color="accent")
        c.label(g(0.6, 3.2), name, pos="left", gap=0)
    c.segment((4.0, 0), (4.0, 6.5), color="ink", width=style.CTRL, dash="dotted")
