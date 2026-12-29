"""F4, Chapter 13, fig:var-layers. Johann Bernoulli's layers: a ray bent by Snell's law lies close to the cycloid.

The cycloid of the race, R = 0.5172 m, from the start to its lowest point, pi R = 1.625 m along and 2R = 1.034 m
down, cut into N = 8 layers of 0.129 m. Layer i has the speed sqrt(2 g y) at its middle, and the ray keeps
sin(theta)/v the same in all, with theta from the upright line; the constant q = 0.2252 s/m makes it end at pi R. The
ray then passes (0.034, 0.129), (0.097, 0.259), ..., (0.948, 0.905) and takes 0.673 s, against 0.721 s on the
cycloid. To scale, with the depth downward.
"""

import math

import numpy as np
from _f4_13 import G, R, T_BOTTOM, cycloid

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N = 8
DEPTH, RUN = 2 * R, math.pi * R
HL = DEPTH / N
V = np.sqrt(2 * G * (np.arange(N) + 0.5) * HL)


def run(q):
    return float(np.sum(HL * np.tan(np.arcsin(q * V))))


lo, hi = 1e-6, (1 - 1e-12) / V[-1]
for _ in range(200):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if run(mid) < RUN else (lo, mid)
Q = 0.5 * (lo + hi)
TH = np.arcsin(Q * V)
XS = np.concatenate([[0.0], np.cumsum(HL * np.tan(TH))])
YS = HL * np.arange(N + 1)
T_LAYERS = float(np.sum(HL / (V * np.cos(TH))))
assert round(Q, 4) == 0.2252 and round(T_LAYERS, 3) == 0.673 and round(T_BOTTOM, 3) == 0.721
assert [round(x, 3) for x in XS[1:4]] == [0.034, 0.097, 0.186] and round(XS[7], 3) == 0.948
assert abs(XS[-1] - RUN) < 1e-9 and round(RUN, 3) == 1.625 and round(DEPTH, 3) == 1.034
assert np.all(np.diff(np.sin(TH) / V) ** 2 < 1e-20) and np.all(np.diff(TH) > 0)

ALT = ("A curve drawn to scale from a start at the top left down to a lowest point 1.625 metres along and 1.034 "
       "metres down. Eight thin dashed lines cut the depth into equal layers. A broken line of eight straight "
       "pieces, one in each layer, starts straight down and turns more toward the level in each lower layer. It "
       "lies close to the smooth cycloid through the same ends. Small arcs mark the angle theta from the upright "
       "line in the third and the seventh layer, larger in the seventh.")


@figure("f4-13-layers", size=(WIDE, 2.6), alt=ALT)
def layers(c):
    for k in range(N + 1):
        c.path([(-0.08, -YS[k]), (RUN + 0.12, -YS[k])], color="light", width=style.CONSTR, dash="dashed")
    phi = math.pi * np.linspace(0, 1, 300) ** 1.5
    cx, cy = cycloid(phi, R)
    c.path(np.stack([cx, -cy], axis=1), color="accent", width=style.CURVE)
    pts = np.stack([XS, -YS], axis=1)
    c.path(pts, color="ink", width=style.VECTOR)
    for p in pts[1:-1]:
        c.point(p, r=1.4)
    for i in (2, 6):
        p = pts[i]
        c.path([p, p + (0, -0.12)], color="muted", width=style.CONSTR)
        c.angle(p, p + (0, -1), pts[i + 1], label=f"\\theta_{i + 1}", r=16)
    c.point(pts[0], r=2.4)
    c.point(pts[-1], r=2.4)
    c.label((RUN + 0.12, -YS[N - 1] - HL / 2), "v_8", pos="right", size="small", gap=2)
    c.label((RUN + 0.12, -HL / 2), "v_1", pos="right", size="small", gap=2)
    ph.dimension(c, (0, 0.1), (RUN, 0.1), f"\\pi R = {RUN:.3f}\\,\\mathrm{{m}}", offset=0.0)
    ph.dimension(c, (-0.22, -DEPTH), (-0.22, 0), f"2R = {DEPTH:.3f}\\,\\mathrm{{m}}", offset=0.0)
