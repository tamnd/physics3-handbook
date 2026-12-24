"""R1, Chapter 1, fig:gal-exr-arms, for exr:gal-unequal-arms. An interferometer with unequal arms: L_1 along the
ether wind v and L_2 across it, drawn with L_1 = 1.5 L_2. A turn by 90 degrees swaps the two directions.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L1, L2 = 2.4, 1.6
assert abs(L1 / L2 - 1.5) < 1e-12

ALT = ("An interferometer seen from above. Light from a lamp on the left meets a half-silvered plate at the centre. "
       "One arm of length L 1 runs to the right to a mirror, along an arrow v that shows the ether wind; the other "
       "arm, of length L 2, shorter, runs up to a second mirror, across the wind.")


@figure("r1-01-exr-arms", size=(0.8 * WIDE, 1.9), alt=ALT)
def exr_arms(c):
    c.polygon([(-1.2, -0.1), (-0.9, -0.1), (-0.9, 0.1), (-1.2, 0.1)], color="ink", width=ph.PART, fill="white")
    c.text((-1.05, 0.1), "lamp", pos="above")
    c.segment((-0.9, 0), (L1, 0), color="accent", width=style.VECTOR)
    c.segment((0, 0), (0, L2), color="accent", width=style.VECTOR)
    c.segment((-0.15, -0.15), (0.15, 0.15), color="ink", width=1.6)
    c.segment((L1, -0.2), (L1, 0.2), color="ink", width=2.0)
    c.segment((-0.2, L2), (0.2, L2), color="ink", width=2.0)
    ph.dimension(c, (L1, -0.4), (0, -0.4), "L_1", offset=0.0)
    ph.dimension(c, (-0.4, 0.0), (-0.4, L2), "L_2", offset=0.0)
    c.arrow((1.0, 1.0), (2.0, 1.0), color="muted", width=1.1)
    c.label((1.5, 1.0), "v", pos="above")
