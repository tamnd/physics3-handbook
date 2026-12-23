"""E3, Chapter 6, fig:frs-beam-area. A beam at theta_1 = 55 degrees on glass with n = 1.5 (so theta_2 = 33.1
degrees, asserted) lights a patch of the boundary of width A (A = 2 units of the drawing). Each beam is drawn as a
shaded band between its two edge rays, through the two ends of the patch. Its cross-section is measured at a right
angle to the band, across its far end: A cos theta_1 for the incident and the reflected beams and A cos theta_2 for
the transmitted beam, which is wider (asserted: the dimension lines are at a right angle to the bands and have these
lengths). The angles are marked at the left end of the patch, from the dashed normal.
"""

import math

import numpy as np

from _e3_06 import W, k_inc, k_ref, k_tra, mark, ray, snell
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

N2, T1 = 1.5, 55.0
T2 = snell(T1, 1.0, N2)
assert round(T2, 1) == 33.1
A = 2.0
P0, P1 = np.array([0.0, 0.0]), np.array([A, 0.0])
KI, KR, KT = k_inc(T1), k_ref(T1), k_tra(T2)
S1, S2 = math.sin(math.radians(T1)), math.sin(math.radians(T2))
LEN = 2.2                                         # the length of the shorter edge ray of each band

# the far ends of the edge rays, chosen so that the two ends of each band lie on one cross-section
I0, I1 = P0 - LEN * KI, P1 - (LEN + A * S1) * KI
R0, R1 = P0 + (LEN + A * S1) * KR, P1 + LEN * KR
T0, T1_ = P0 + (LEN + 0.4 + A * S2) * KT, P1 + (LEN + 0.4) * KT
for (p, q), k, w in (((I0, I1), KI, A * math.cos(math.radians(T1))), ((R0, R1), KR, A * math.cos(math.radians(T1))),
                     ((T0, T1_), KT, A * math.cos(math.radians(T2)))):
    assert abs((q - p) @ k) < 1e-12 and abs(np.linalg.norm(q - p) - w) < 1e-12
assert A * math.cos(math.radians(T2)) > 1.4 * A * math.cos(math.radians(T1))

ALT = ("Air above a horizontal boundary and glass below. A beam, drawn as a shaded band between two edge rays, comes "
       "down from the upper left at theta 1 from the dashed normal and lights a patch of the boundary of area A. The "
       "reflected beam leaves the same patch up to the right, and the transmitted beam goes down into the glass at the "
       "smaller angle theta 2. Across the end of each band a dimension line, at a right angle to the band, gives its "
       "width: A cos theta 1 for the incident and the reflected beams, and A cos theta 2 for the transmitted beam, "
       "which is visibly wider.")


@figure("e3-06-beam-area", size=(W(0.8), 2.9), alt=ALT)
def beam_area(c):
    c.region([(-2.6, 0.0), (4.6, 0.0), (4.6, -3.5), (-2.6, -3.5)], color="muted", k=0.86)
    for band in ([I0, P0, P1, I1], [P0, R0, R1, P1], [P0, T0, T1_, P1]):
        c.path(band, color="accent!20", width=0.1, closed=True, fill="accent!20", layer=FILL)
    c.segment((-2.6, 0.0), (4.6, 0.0), color="ink", width=style.VECTOR)
    c.segment((0.0, 1.5), (0.0, -1.35), color="muted", width=style.CTRL, dash="dashed")
    for p, q in ((I0, P0), (I1, P1), (P0, R0), (P1, R1), (P0, T0), (P1, T1_)):
        ray(c, p, q, color="accent", width=style.VECTOR, at=0.5)
    c.segment(P0, P1, color="ink", width=2.4)
    c.label((P0 + P1) / 2, "A", pos="below", gap=4)
    mark(c, P0, (0.0, 1.0), I0, r"\theta_1", r=16)
    mark(c, P0, (0.0, -1.0), T0, r"\theta_2", r=18)
    ph.dimension(c, I0, I1, r"A\cos\theta_1", offset=0.25)
    ph.dimension(c, R0, R1, r"A\cos\theta_1", offset=0.25)
    ph.dimension(c, T0, T1_, r"A\cos\theta_2", offset=-0.25)
    c.text((4.6, 0.0), "air", pos="above left", gap=3)
    c.text((4.6, 0.0), "glass", pos="below left", gap=3)
