"""F4, Chapter 10, fig:bsl-exr-annulus. The ring-shaped head of exr:bsl-annulus.

b = 7.5 cm, a = 15 cm. (a) The ring from above, a tint of accent between the two held circles, with b and a marked.
(b) The radial part R = Y_0(kb) J_0(kr) - J_0(kb) Y_0(kr) of the lowest round mode, k = 0.4164 per cm (41.64 per m,
asserted), scaled to a crest of 1 (accent), against r from 7.5 to 15 cm, with the string sine sin(pi(r - b)/(a - b))
dashed. The crest of R is at 10.99 cm (asserted below 11.1), left of the middle 11.25 cm.
"""

import math

import numpy as np
from _f4_10 import jn, y0

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

B, A = 7.5, 15.0


def g(k):
    return jn(0, k * B) * y0(k * A) - jn(0, k * A) * y0(k * B)


lo, hi = 0.40, 0.43
assert g(lo) * g(hi) < 0
for _ in range(60):
    m = 0.5 * (lo + hi)
    lo, hi = (m, hi) if g(m) * g(lo) > 0 else (lo, m)
K = 0.5 * (lo + hi)
assert round(100 * K, 2) == 41.64
R = np.linspace(B, A, 1001)
RAD = y0(K * B) * jn(0, K * R) - jn(0, K * B) * y0(K * R)
RAD = RAD / RAD[np.argmax(np.abs(RAD))]
CREST = float(R[np.argmax(RAD)])
assert 10.9 < CREST < 11.1
SINE = np.sin(math.pi * (R - B) / (A - B))

ALT = ("(a) A ring seen from above, shaded between an inner circle of radius b and an outer circle of radius a, twice "
       "as large; the head is held on both circles. (b) The shape of its lowest round mode across the ring, from 7.5 "
       "to 15 centimetres: a single hump, highlighted, zero at both edges, with its top at about 11 centimetres. "
       "The dashed sine of a string of the same length has its top at the middle, 11.25 centimetres, so the mode "
       "leans a little toward the inner edge.")


@figure("f4-10-exr-annulus", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def annulus(a, b):
    t = np.linspace(0, 2 * math.pi, 145)
    ring = np.vstack([np.stack([np.cos(t), np.sin(t)], axis=1), np.stack([0.5 * np.cos(t[::-1]), 0.5 * np.sin(t[::-1])],
                                                                         axis=1)])
    a.path(ring, color=None, closed=True, fill=tint("accent", 0.6), layer=1)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    a.circle((0, 0), 0.5, color="ink", width=style.CURVE)
    a.path([(0, 0), (0.5, 0)], color="ink", width=style.CTRL, arrow="->")
    a.label((0.25, 0), "b", pos="below", size="small", gap=2)
    a.path([(0, 0), (-0.7071, 0.7071)], color="ink", width=style.CTRL, arrow="->")
    a.label((-0.62, 0.62), "a", pos="below left", size="small", gap=2)
    a.point((0, 0), r=1.2)
    a.caption = "from above"

    f = ph.Frame(b, (7.5, 15), (0, 1.15), box=(0, 0, 2.9, 1.6))
    f.axes("r", "R", "cm", "", xticks=[7.5, 10, 11.25, 12.5, 15], xticklabels=["7.5", "10", "", "12.5", "15"],
           yticks=[0, 0.5, 1], grid=False)
    b.path([f(11.25, 0), f(11.25, 1.05)], color="light", width=style.GRID)
    f.curve((R, SINE), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((R, RAD), color="accent")
    f.point(CREST, 1.0, color="accent", r=1.8)
    b.caption = "across the ring"
