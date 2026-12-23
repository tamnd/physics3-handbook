"""E3, Chapter 6, fig:frs-exr-stokes (exr:frs-stokes). Stokes's argument at a boundary between n1 (above) and n2
(below), drawn with theta_1 = 45 degrees and n2/n1 = 1.5 (theta_2 = 28.1 degrees, asserted).

(a) An incident wave of amplitude 1 splits into a reflected wave r and a transmitted wave t.
(b) The same waves reversed: r comes in from the upper right and t comes up from material 2. The reversed r splits
into r^2 (reflected, up to the left) and rt (transmitted, down to the left into material 2); the reversed t splits
into tt' (transmitted, up to the left) and tr' (reflected back into material 2, down to the left). The two waves
that leave along each direction are drawn as a pair of parallel arrows, a little apart; what comes from r is drawn
in the accent colour and what comes from t in ink. The figure states no sums: the reader works them out.
"""

import math

import numpy as np

from _e3_06 import W, k_inc, k_ref, k_tra, ray, snell
from phb.figlib import figure, style

T1, N2 = 45.0, 1.5
T2 = snell(T1, 1.0, N2)
assert round(T2, 1) == 28.1
O = np.array([0.0, 0.0])
L = 1.7                                           # the length of a drawn wave
D = 0.09                                          # half the gap between the arrows of a pair
KI, KR, KT = k_inc(T1), k_ref(T1), k_tra(T2)
UP_LEFT = -KI                                     # the reversed incident direction
DOWN_LEFT = np.array([-math.sin(math.radians(T2)), -math.cos(math.radians(T2))])
# the reversed r, transmitted, goes down to the left at theta_2; the reversed t, reflected, too
assert abs(DOWN_LEFT @ np.array([0.0, -1.0]) - math.cos(math.radians(T2))) < 1e-12 and DOWN_LEFT[0] < 0

ALT = ("Two drawings of a horizontal boundary, with n 1 above and n 2 below. (a) An incident wave of amplitude 1 comes "
       "down from the upper left to a point on the boundary; a reflected wave r leaves up to the right and a "
       "transmitted wave t goes down to the right. (b) The same waves reversed: r comes in from the upper right and t "
       "comes up from below on the right. Up to the left leave two parallel waves, r squared and t t prime; down to the "
       "left, into the lower material, leave two parallel waves, r t and t r prime.")


def _deg(v):
    return math.degrees(math.atan2(v[1], v[0]))


def _scene(c):
    c.region([(-2.0, 0.0), (2.0, 0.0), (2.0, -1.75), (-2.0, -1.75)], color="muted", k=0.86)
    c.segment((-2.0, 0.0), (2.0, 0.0), color="ink", width=style.VECTOR)
    c.segment((0.0, 1.35), (0.0, -1.5), color="muted", width=style.CTRL, dash="dashed")
    c.label((2.0, 0.0), "n_1", pos="above left", gap=3)
    c.label((2.0, 0.0), "n_2", pos="below left", gap=3)


def _pair(c, u, labels, colors):
    """Two parallel waves leaving O along u, D either side of the line, with their names on the outer sides."""
    n = np.array([-u[1], u[0]])
    for s, label, color in zip((1, -1), labels, colors, strict=True):
        p = O + s * D * n
        q = p + L * u
        ray(c, p, q, color=color, width=style.CURVE, at=0.6)
        c.label(q, label, pos=_deg(u + 1.3 * s * n), color=color, gap=2.5)


@figure("e3-06-exr-stokes", size=(W(1.0), 2.2), panels=2, alt=ALT)
def stokes(a, b):
    _scene(a)
    ray(a, O - L * KI, O, color="accent", width=style.CURVE, at=0.55)
    ray(a, O, O + L * KR, color="accent", width=style.CURVE, at=0.6)
    ray(a, O, O + L * KT, color="accent", width=style.CURVE, at=0.6)
    a.label(O - L * KI, "1", pos="above left", gap=2)
    a.label(O + L * KR, "r", pos="above right", gap=2)
    a.label(O + L * KT, "t", pos="below right", gap=2)
    a.caption = "the three waves"

    _scene(b)
    ray(b, O + L * KR, O, color="accent", width=style.CURVE, at=0.45)
    ray(b, O + L * KT, O, color="ink", width=style.CURVE, at=0.45)
    b.label(O + L * KR, "r", pos="above right", color="accent", gap=2)
    b.label(O + L * KT, "t", pos="below right", gap=2)
    # up to the left: r^2 (from r) on the upper side, tt' (from t) on the lower side
    _pair(b, UP_LEFT, (r"tt'", r"r^2"), ("ink", "accent"))
    # down to the left into material 2: rt (from r) and tr' (from t)
    _pair(b, DOWN_LEFT, (r"rt", r"tr'"), ("accent", "ink"))
    b.caption = "the waves reversed"
