"""F4, Chapter 10, fig:bsl-drum-mode. The membrane mode (1, 2) of a drum head, the start of the moving figure.

(a) The head at the top of its swing, u = h J_1(7.0156 r) cos(phi) with h = 0.32 on the unit disc, seen from the
elevation 28 degrees and turned by 35 degrees: 10 rings by 36 sectors of quads, drawn back to front, each filled by
its height (tints of accent up, of ink down, darker for a larger height), with a thin mesh. The rim is held flat.
(b) The shape along phi = 0, J_1(7.0156 r/a) from r = 0 to a (accent), with its zero at 0.546 a (asserted) as a dot.
The moving figure interactive/bsl-drum starts at n = 1, k = 2, t = 0, as drawn here.
"""

import math

import numpy as np
from _f4_10 import jn, zero

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

N, K, H = 1, 2, 0.32
EL, AZ = math.radians(28), math.radians(35)
J = zero(N, K)
R0 = zero(N, 1) / J
assert round(J, 4) == 7.0156 and round(R0, 3) == 0.546
PEAK = float(np.max(np.abs(jn(N, np.linspace(0, J, 400)))))


def proj(x, y, z):
    xr = x * math.cos(AZ) + y * math.sin(AZ)
    yr = -x * math.sin(AZ) + y * math.cos(AZ)
    return (xr, yr * math.sin(EL) + z * math.cos(EL)), yr


def height(r, p):
    return H * float(jn(N, J * r)) * math.cos(N * p) / PEAK


def quads(nr=10, nph=36):
    out = []
    rs = np.linspace(0, 1, nr + 1)
    ps = np.linspace(0, 2 * math.pi, nph + 1)
    for i in range(nr):
        for j in range(nph):
            corners = [(rs[i], ps[j]), (rs[i + 1], ps[j]), (rs[i + 1], ps[j + 1]), (rs[i], ps[j + 1])]
            pts, depth = [], 0.0
            for r, p in corners:
                q, d = proj(r * math.cos(p), r * math.sin(p), height(r, p))
                pts.append(q)
                depth += d / 4
            u = height((rs[i] + rs[i + 1]) / 2, (ps[j] + ps[j + 1]) / 2) / H
            out.append((depth, u, pts))
    out.sort(key=lambda t: -t[0])
    return out


ALT = ("(a) A drum head seen at a slant, at the top of its swing. One half bulges up, highlighted, and the other half "
       "dips down, grey; near the rim each half turns over again into a ring of the opposite sign, beyond a nodal "
       "circle. The rim stays flat. (b) The shape along one radius: it rises from zero at the centre to a peak, "
       "crosses zero at 0.546 of the radius, marked with a dot, swings down and comes back to zero at the rim.")


@figure("f4-10-drum-mode", size=(FULL, 2.1), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def drum_mode(a, b):
    for _, u, pts in quads():
        k = 0.82 - 0.5 * min(1.0, abs(u))
        shade = tint("accent", k) if u >= 0 else tint("ink", k + 0.05)
        a.path(pts, color=tint("ink", 0.45), width=style.CONSTR, closed=True, fill=shade, layer=1)
    t = np.linspace(0, 2 * math.pi, 181)
    a.path([proj(math.cos(p), math.sin(p), 0.0)[0] for p in t], color="ink", width=style.VECTOR)
    a.caption = "the head at the top of its swing"

    f = ph.Frame(b, (0, 1), (-0.5, 0.65), box=(0, 0, 2.4, 1.6))
    f.axes("r/a", "", "", "", xticks=[0, 0.5, 1], yticks=[-0.4, 0, 0.4], grid=False, xat=-0.5)
    b.path([f(0, 0), f(1, 0)], color="light", width=style.GRID)
    rr = np.linspace(0, 1, 401)
    f.curve((rr, jn(N, J * rr)), color="accent")
    f.point(R0, 0.0, color="accent", r=1.8)
    b.label(f(R0, 0.0), "0.546", pos="above right", size="small", gap=2.5)
    b.caption = "along $\\varphi = 0$"
