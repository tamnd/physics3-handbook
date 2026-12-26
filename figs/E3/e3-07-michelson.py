"""E3, Chapter 7, fig:ifr-michelson. The Michelson interferometer, seen from above, not to scale.

(a) The plan. Light from the source S falls on the beam splitter BS, a glass plate at 45 degrees whose metal layer
lies on the face away from S. The layer reflects half of the light up to M1 and passes half on to M2. The beam to M1
crosses the glass of BS on the way in, again after the reflection on the back face, and once more on its way back
down to the screen: three times. The beam to M2 crosses BS once on the way in and is reflected off the layer from
the air side on its way back: once. So the compensator C, a plate of the same glass with no layer, parallel to BS,
sits in the arm of M2, and each beam crosses the glass three times. The beams out and back are drawn a little apart
(by 2 E) so that both can be seen; the reflections are computed at the plane of the layer. A double arrow marks the
move x of M2.

(b) Seen from the screen, M2 lies at its image M2' in BS, behind M1 at the distance d: a film of air. A ray at the
angle theta to the axis reflects from M1 at A and from M2' at B; the second ray crosses the plane of M1 again at Q.
The foot of the perpendicular from Q on the first ray is F, and the path difference AB + BQ - AF = 2 d cos theta
(asserted).
"""

import math

import numpy as np

from _e3_02 import glass, mark
from _e3_06 import lamp
from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

# ---------------------------------------------------------------------------------------------- (a) the plan
E = 0.06                    # half the drawn gap between a beam out and the same beam back
HP, TP = 0.42, 0.09         # half the length and the thickness of a plate
XS = -2.3                   # the source
XC = 1.0                    # the compensator
XM2, YM1, YSC = 2.05, 1.75, -1.6     # M2, M1 and the screen
NRM = np.array([1.0, -1.0]) / math.sqrt(2)     # the normal of BS toward the layer, away from S
TAN = np.array([1.0, 1.0]) / math.sqrt(2)
K = TP / 2 * math.sqrt(2)   # the layer is the line x - y = K
assert np.dot(np.array([XS, 0.0]), NRM) < 0     # S lies on the other side of the plate from the layer


def plate(c, centre, layer):
    """A glass plate at 45 degrees about centre; layer draws the metal on the face toward NRM."""
    centre = np.asarray(centre, float)
    a, b = centre - HP * TAN, centre + HP * TAN
    h = TP / 2 * NRM
    pts = [a - h, b - h, b + h, a + h]
    glass(c, pts, k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    if layer:
        c.segment(a + h, b + h, color="ink", width=2.0)


# ---------------------------------------------------------------------------------------------- (b) the film
TH = math.radians(28.0)
YM, DD = 1.5, 0.6           # the drawn height of M1 above the screen and the drawn d
U = np.array([math.sin(TH), math.cos(TH)])     # the ray going up
V = np.array([math.sin(TH), -math.cos(TH)])    # the rays coming back down
A = np.array([0.6, YM])
B = A + DD / math.cos(TH) * U
Q = B + DD / math.cos(TH) * V
F = A + float(np.dot(Q - A, V)) * V
assert abs(B[1] - (YM + DD)) < 1e-12 and abs(Q[1] - YM) < 1e-12
assert abs(np.linalg.norm(B - A) + np.linalg.norm(Q - B) - np.linalg.norm(F - A) - 2 * DD * math.cos(TH)) < 1e-12

ALT = ("Two panels, seen from above, not to scale. (a) Light from the source S on the left meets the beam splitter BS, "
       "a glass plate at 45 degrees with a metal layer on the face away from S. Half of the light goes up to the "
       "mirror M1 and back. Half goes on to the right, through the compensator C, a plate of the same glass parallel "
       "to BS, to the mirror M2 and back. Arrows show each beam going out and coming back. Both returning beams go "
       "down to the screen. A double arrow at M2 shows that it can move. (b) Seen from the screen, M1 and the image "
       "M2 prime of M2 are parallel, with M2 prime behind M1 at the distance d. The gap between them is a film of "
       "air. A ray at the angle theta to the axis reflects from both, and the two reflected rays are parallel. Their "
       "path difference is 2 d cos theta.")


@figure("e3-07-michelson", size=(W(1.0), 2.5), panels=2, ratios=(1.5, 1.1), share=False, alt=ALT)
def michelson(a, b):
    # ------------------------------------------------------------------------------------- (a) the plan
    plate(a, (0.0, 0.0), True)
    plate(a, (XC, 0.0), False)
    ph.surface(a, (XM2, -0.45), (XM2, 0.45))
    ph.surface(a, (K + 0.45, YM1), (K - 0.45, YM1))
    a.segment((-0.55, YSC), (0.65, YSC), color="ink", width=1.6)
    lamp(a, (XS, E), s=0.14, up=(-1.0, 0.0))
    xo, xb = E + K, -E + K          # the arm of M1: out and back
    ray(a, (XS + 0.16, E), (xo, E), at=0.55)                # S to the layer
    ray(a, (xo, E), (XM2, E), at=0.75)                      # on to M2, through C
    ray(a, (XM2, -E), (xb, -E), at=0.3)                     # back from M2 to the layer
    ray(a, (xo, E), (xo, YM1), at=0.6)                      # up to M1
    ray(a, (xb, YM1), (xb, -E), at=0.5)                     # back down from M1
    ray(a, (xb, -E), (xb, YSC), at=0.6)                     # both beams to the screen
    a.arrow((XM2 + 0.05, -0.68), (XM2 + 0.55, -0.68), width=style.VECTOR, both=True)
    a.label((XM2 + 0.3, -0.68), "x", pos="below", gap=3)
    a.label((XS, E + 0.14), "S", pos="above", gap=3)
    a.label(HP * TAN + (0.05, 0.05), r"\mathrm{BS}", pos="right", gap=2)
    a.label((XC, 0.0) + HP * TAN + (0.05, 0.05), r"\mathrm{C}", pos="right", gap=2)
    a.label((XM2, 0.45), "M_2", pos="above left", gap=2)
    a.label((K + 0.45, YM1), "M_1", pos="right", gap=4)
    a.text((0.65, YSC), "screen", pos="right", gap=4)
    a.caption = "the plan"
    # ------------------------------------------------------------------------------------- (b) seen from the screen
    x0, x1 = -1.35, 1.85
    b.region([(x0, YM), (x1, YM), (x1, YM + DD), (x0, YM + DD)], color="muted", k=0.9)
    b.segment((x0, YM), (x1, YM), color="ink", width=1.6)
    b.segment((x0, YM + DD), (x1, YM + DD), color="ink", width=1.6, dash="dashed")
    b.segment((-0.3, 0.0), (1.5, 0.0), color="ink", width=1.6)
    b.text((1.5, 0.0), "screen", pos="right", gap=4)
    ln = 1.05
    ray(b, A - ln * U, A, at=0.5)
    b.segment(A, B, color="accent", width=style.CURVE)
    b.segment(B, Q, color="accent", width=style.CURVE)
    ray(b, A, A + ln * V, at=0.6)
    ray(b, Q, Q + ln * V, at=0.6)
    b.segment(Q, F, color="muted", width=style.CTRL, dash="dashed")
    b.segment(A, A - (0.0, 0.62), color="muted", width=style.CTRL, dash="dashed")
    mark(b, A, A - (0.0, 1.0), A - U, r"\theta", r=20)
    ph.dimension(b, (x1, YM), (x1, YM + DD), "d", offset=-0.18)
    b.label((x0, YM), "M_1", pos="left", gap=3)
    b.label((x0, YM + DD), "M_2'", pos="left", gap=3)
    b.text((x0 + 0.08, YM + DD / 2), "air film", pos="right", gap=0)
    b.label((0.75, YM + DD + 0.12), r"\Delta L = 2d\cos\theta", pos="above", gap=2)
    b.caption = "seen from the screen"
