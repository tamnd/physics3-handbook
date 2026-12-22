"""F4, Chapter 2, fig:ctr-paths. The integral from 0 to 1 + i along two paths, for f = z and for f = conj(z).

(a) The straight path z = t(1 + i) (accent) and the bent path along the real axis to 1 and then up to 1 + i (ink),
with arrows. (b) The running integral F(t) = integral of f dz from 0 to the moving point, in the plane of its
values, for each path in its colour: solid for f = z and dashed for f = conj(z). For f = z the straight path gives
F = i t^2, up the imaginary axis, and the bent path F = t^2/2 out to 1/2 and then (1 + i s)^2/2; both end at i. For
f = conj(z) the straight path gives F = t^2, along the real axis to 1, and the bent path t^2/2 and then
1/2 + s^2/2 + i s, to 1 + i. The ends (dots) are asserted from sums of the integrand along each path.
"""

import numpy as np
from _f4_01 import seg, xy, zaxes
from _f4_02 import along

from phb.figlib import WIDE, figure, style

STRAIGHT = seg(0, 1 + 1j, 401)
BENT = np.concatenate([seg(0, 1, 201), seg(1, 1 + 1j, 201)[1:]])


def running(f, zs):
    mid = (zs[1:] + zs[:-1]) / 2
    return np.concatenate([[0], np.cumsum(f(mid) * np.diff(zs))])


def ident(z):
    return z


RUNS = {(p, k): running(f, zs) for p, zs in (("s", STRAIGHT), ("b", BENT)) for k, f in (("z", ident), ("c", np.conj))}
ENDS = {"sz": 1j, "bz": 1j, "sc": 1, "bc": 1 + 1j}
for (p, k), r in RUNS.items():
    assert abs(r[-1] - ENDS[p + k]) < 1e-9
assert abs(RUNS["b", "z"][200] - 0.5) < 1e-9 and np.allclose(RUNS["s", "z"].real, 0, atol=1e-12)

ALT = ("(a) A plane with axes x and y. A straight coloured path runs from the origin to the point 1 plus i, and a "
       "bent dark path runs along the x axis to 1 and then straight up to the same point; arrows show the direction. "
       "(b) The plane of the values of the integral. For f equal to z, the solid coloured curve runs straight up "
       "the imaginary axis from 0 to i, and the solid dark curve runs out along the real axis to one half and then "
       "bends back up to i. For f equal to the conjugate of z, the dashed coloured curve runs along the real axis "
       "to 1, and the dashed dark curve runs out to one half, then up and to the right to 1 plus i. Dots mark the "
       "ends i, 1 and 1 plus i.")


@figure("f4-02-paths", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def paths(a, b):
    a.view(-0.3, 1.45, -0.3, 1.4)
    zaxes(a, -0.15, 1.2, -0.15, 1.2, xticks=[1], yticks=[1])
    a.path(xy(STRAIGHT), color="accent", width=style.CURVE)
    a.path(xy(BENT), color="ink", width=style.CURVE)
    for zs, col, t in ((STRAIGHT, "accent", 0.5), (BENT, "ink", 0.25), (BENT, "ink", 0.75)):
        along(a, xy(zs), t, color=col, width=style.CURVE)
    a.point((0.0, 0.0), r=1.8)
    a.point((1.0, 1.0), "1 + i", pos="above", r=1.8)
    a.caption = "two paths"

    b.view(-0.3, 1.75, -0.3, 1.4)
    zaxes(b, -0.15, 1.35, -0.15, 1.2, xticks=[0.5], yticks=[], names=("\\mathrm{Re}\\,F", "\\mathrm{Im}\\,F"))
    for (p, k), r in RUNS.items():
        b.path(xy(r), color="accent" if p == "s" else "ink", width=style.CURVE,
               dash="solid" if k == "z" else "dashed")
    b.point((0.0, 1.0), "i", pos="left", r=1.8)
    b.point((1.0, 0.0), "1", pos="below", r=1.8)
    b.point((1.0, 1.0), "1 + i", pos="above", r=1.8)
    b.caption = "the integrals"
